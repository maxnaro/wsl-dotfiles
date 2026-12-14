import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class EnvironmentOwnership(unittest.TestCase):
    def test_bash_and_zsh_owned_and_manual_environments(self):
        for shell in ('bash', 'zsh'):
            if not shutil.which(shell):
                continue
            with self.subTest(shell=shell), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                for name in ('project/.venv', 'other/.venv'):
                    activate = root / name / 'bin/activate'
                    activate.parent.mkdir(parents=True)
                    activate.write_text('VIRTUAL_ENV="${PWD}/.venv"; export VIRTUAL_ENV\ndeactivate() { unset VIRTUAL_ENV; }\n')
                (root/'project/child').mkdir()
                (root/'project-sibling').mkdir()
                script = '''source "$1"
cd "$2/project"; _dotfiles_auto_venv; [[ "$VIRTUAL_ENV" == "$PWD/.venv" ]] || exit 1
cd child; _dotfiles_auto_venv; [[ -n "$VIRTUAL_ENV" ]] || exit 2
cd "$2/project-sibling"; _dotfiles_auto_venv; [[ -z "${VIRTUAL_ENV:-}" ]] || exit 3
VIRTUAL_ENV="$2/manual"; export VIRTUAL_ENV
cd "$2/other"; _dotfiles_auto_venv; [[ "$VIRTUAL_ENV" == "$2/manual" ]] || exit 4
'''
                result = subprocess.run([shell, '-c', script, 'test', str(ROOT/'scripts/.scripts/auto_venv.sh'), tmp], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)

    @unittest.skipUnless(shutil.which('fish'), 'Fish unavailable')
    def test_fish_owned_and_manual_environments(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ('project/.venv', 'other/.venv'):
                activate = root/name/'bin/activate.fish'
                activate.parent.mkdir(parents=True)
                activate.write_text('set -gx VIRTUAL_ENV "$PWD/.venv"\nfunction deactivate; set -e VIRTUAL_ENV; end\n')
            (root/'project/child').mkdir()
            (root/'project-sibling').mkdir()
            script = '''source $argv[1]
cd $argv[2]/project; test "$VIRTUAL_ENV" = "$PWD/.venv"; or exit 1
cd child; test -n "$VIRTUAL_ENV"; or exit 2
cd $argv[2]/project-sibling; test -z "$VIRTUAL_ENV"; or exit 3
set -gx VIRTUAL_ENV $argv[2]/manual
cd $argv[2]/other; test "$VIRTUAL_ENV" = "$argv[2]/manual"; or exit 4
'''
            env = dict(os.environ, HOME=tmp, DOTFILES_NO_TMUX='1')
            result = subprocess.run(['fish', '--no-config', '-ic', script, str(ROOT/'fish/.config/fish/conf.d/auto_venv.fish'), tmp], env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)

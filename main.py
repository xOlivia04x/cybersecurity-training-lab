"""Interactive, local-only cybersecurity training simulation."""
import json
from pathlib import Path
from scoring import RULES, score


def main():
    config = json.loads(Path(__file__).with_name('system_config.json').read_text())
    print('Welcome to the fictional Cedar Academy security lab!')
    print('Read student_guide.md before starting. Changes are simulated only.')
    while True:
        print('\nSystem settings:')
        for i, (key, _, _) in enumerate(RULES, 1):
            print(f'{i}. {key}: {config[key]}')
        print(f'Current score: {score(config)}/100')
        choice = input('Choose a setting to edit (1-10), or q to finish: ').strip().lower()
        if choice == 'q':
            print(f'Final score: {score(config)}/100')
            return
        try:
            index = int(choice) - 1
            if not 0 <= index < len(RULES):
                raise ValueError
            key, target, _ = RULES[index]
            raw = input(f'New value for {key}: ').strip().lower()
            if type(target) is bool:
                if raw not in ('true', 'false'):
                    raise ValueError
                config[key] = raw == 'true'
            else:
                value = int(raw)
                if not 1 <= value <= 128:
                    raise ValueError
                config[key] = value
        except ValueError:
            print('Invalid input. Enter a valid number or true/false as appropriate.')

if __name__ == '__main__':
    main()

# Cybersecurity Training Lab

A beginner-friendly, CyberPatriot-inspired Python simulation that teaches security configuration review and system hardening through a fictional school scenario. This independent educational project is not affiliated with CyberPatriot.

## Features
- Ten simulated security configuration challenges
- Interactive command-line interface
- Live scoring out of 100
- Student activity guide and instructor lesson plan
- Automated unit tests

## Program Demonstration

The simulator provides real-time scoring as students identify and correct security vulnerabilities.

![Cybersecurity Training Lab Demo](demo.png)

## Getting started
Requires Python 3. No external packages or administrator privileges are needed.

```bash
python main.py
```

On systems where Python 3 is invoked as `python3`, use `python3 main.py` instead.

Read [the student guide](student_guide.md) for the scenario and security policy. Select a setting by number and enter a new value. Each correct setting earns ten points. Quit with `q`; restarting resets the challenge.

## Run tests

```bash
python -m unittest -v
```

## Project files
- `main.py`: interactive simulation
- `scoring.py`: security rules and scoring logic
- `system_config.json`: fictional starting configuration
- `student_guide.md`: student activity
- `instructor_guide.md`: lesson plan and answer key
- `test_scoring.py`: scoring tests

## Educational purpose
Inspired by my experience training CyberPatriot team members, this project is designed to make cybersecurity concepts approachable through hands-on learning. It demonstrates Python, JSON, input validation, automated testing, and technical lesson design.

## Scope and limitations
This is a configuration simulator, not a virtual machine, vulnerability scanner, or real system-hardening tool. It does not modify the host computer, connect to networks, or access real accounts. The scoring rules reflect a fictional school policy and are not a complete security standard.

## License
MIT

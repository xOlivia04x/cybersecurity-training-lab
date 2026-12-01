# Student challenge: Secure Cedar Academy

## Scenario
You are the junior security administrator for a fictional school. A recent review found that its computer configuration does not meet school policy. Your job is to inspect and correct the settings without changing any real computer.

## Instructions
1. Run `python main.py`.
2. Inspect each setting and decide whether it meets the policy below.
3. Select its number and enter a new value (`true`, `false`, or a number for password length).
4. Observe your score and explain why each change matters.
5. Enter `q` to finish. Restart the program for a fresh challenge.

## Security policy
- Only authorized users may have accounts; only necessary administrators may have elevated privileges.
- Passwords must contain at least 15 characters in this exercise.
- The firewall and automatic security updates must be enabled.
- Guest access is not permitted.
- Private files must not be publicly accessible.
- Unused services must be disabled.
- Users must sign in manually and screen locking must be enabled.

## Reflection
- Why should ordinary users not have administrator privileges?
- How do updates and firewalls serve different purposes?
- Why is a long password not the only protection an account needs?
- What could happen if private files were publicly accessible?

Goal: 100 points and an explanation of each fix.

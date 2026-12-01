# Instructor guide

Audience: beginner students, approximately ages 12–17. Suggested duration: 35–45 minutes. No networking or administrator access required.

## Learning objectives
Students will identify common insecure configurations, explain least privilege and defense in depth, and apply fictional system-hardening policies.

## Lesson plan
- 5 minutes: introduce the fictional school and discuss security.
- 10 minutes: demonstrate inspecting a setting and interpreting its value.
- 15 minutes: let students complete the challenge independently or in pairs.
- 10 minutes: review fixes and discuss the reflection questions.

## Answer key
| Setting | Secure value | Reason |
|---|---|---|
| unauthorized_account | false | Limit access to approved users |
| excess_admin_privileges | false | Apply least privilege |
| minimum_password_length | 15 or higher | Encourage longer passwords |
| firewall_enabled | true | Control network traffic |
| updates_enabled | true | Address known software flaws |
| guest_access | false | Enforce the fictional school's access policy |
| private_files_public | false | Protect confidential information |
| unused_service_enabled | false | Reduce unnecessary exposure |
| automatic_login | false | Require authentication |
| screen_lock_enabled | true | Protect unattended sessions |

Each correct setting earns 10 points. Assess understanding separately by asking students to explain their changes. The score measures compliance with this fictional policy, not the security of a real system. Discuss MFA, unique passwords, and the importance of context in real-world security decisions.

## Safety
This program edits only an in-memory dictionary. Do not ask students to change school, workplace, or personal system settings. No real accounts, services, or networks are accessed.

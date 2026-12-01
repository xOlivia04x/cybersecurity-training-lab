"""Evaluate fictional system settings; never inspect the host computer."""
RULES = [
    ('unauthorized_account', False, 'Remove unauthorized account'),
    ('excess_admin_privileges', False, 'Remove unnecessary administrator privileges'),
    ('minimum_password_length', 15, 'Require at least 15 password characters'),
    ('firewall_enabled', True, 'Enable firewall'),
    ('updates_enabled', True, 'Enable automatic security updates'),
    ('guest_access', False, 'Disable guest access'),
    ('private_files_public', False, 'Restrict private file access'),
    ('unused_service_enabled', False, 'Disable unused service'),
    ('automatic_login', False, 'Disable automatic login'),
    ('screen_lock_enabled', True, 'Enable screen locking'),
]

def passes(config, key, target):
    value = config.get(key)
    if type(target) is int:
        return type(value) is int and value >= target
    return type(value) is bool and value == target

def score(config):
    return 10 * sum(passes(config, key, target) for key, target, _ in RULES)

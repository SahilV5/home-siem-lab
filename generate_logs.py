import random
import datetime

attacker_ip = "192.168.1.105"
usernames = ["root", "admin", "user", "ubuntu", "pi"]

log_lines = []

# 47 failed login attempts (brute force attack)
base_time = datetime.datetime(2026, 3, 23, 2, 14, 0)
for i in range(47):
    t = base_time + datetime.timedelta(seconds=i*3)
    ts = t.strftime("%b %d %H:%M:%S")
    user = random.choice(usernames)
    port = random.randint(40000, 65000)
    line = f"{ts} ubuntu-server sshd[1337]: Failed password for {user} from {attacker_ip} port {port} ssh2"
    log_lines.append(line)

# 1 successful login — attacker got in
t = base_time + datetime.timedelta(seconds=47*3 + 10)
ts = t.strftime("%b %d %H:%M:%S")
log_lines.append(f"{ts} ubuntu-server sshd[1337]: Accepted password for root from {attacker_ip} port 52341 ssh2")

# 5 normal logins from legitimate user
legit_ip = "10.0.0.5"
for i in range(5):
    t = base_time + datetime.timedelta(hours=i+1)
    ts = t.strftime("%b %d %H:%M:%S")
    log_lines.append(f"{ts} ubuntu-server sshd[1338]: Accepted password for jsmith from {legit_ip} port 55123 ssh2")

with open("logs/auth.log", "w") as f:
    f.write("\n".join(log_lines))

print(f"✅ Generated {len(log_lines)} log entries in logs/auth.log")

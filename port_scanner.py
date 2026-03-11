import socket       # للتواصل مع الشبكة
import threading    # لتشغيل أكتر من scan في نفس الوقت (أسرع)
import datetime     # لتسجيل وقت الـ scan

# ================================================
# 🔍 Simple Port Scanner
# Author: Kareem Mohamed Elnady
# Description: Scans a target host for open ports
#              and identifies running services.
# ================================================

# أشهر الـ ports وأسماء الـ services بتاعتها
COMMON_SERVICES = {
    21:   "FTP",
    22:   "SSH",
    23:   "Telnet",
    25:   "SMTP",
    53:   "DNS",
    80:   "HTTP",
    110:  "POP3",
    143:  "IMAP",
    443:  "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Proxy",
    8443: "HTTPS-Alt",
}

open_ports = []       # قائمة بالبورتات المفتوحة
lock = threading.Lock()  # لضمان إن الـ threads متبوظش بعضها


def scan_port(target, port, timeout=1):
    """
    بتحاول تفتح connection على بورت معين.
    لو نجح = البورت مفتوح.
    لو فشل = البورت مغلق.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)           # انتظر ثانية بس
        result = sock.connect_ex((target, port))  # 0 = مفتوح
        sock.close()

        if result == 0:
            service = COMMON_SERVICES.get(port, "Unknown")
            with lock:
                open_ports.append((port, service))
                print(f"  [+] Port {port:<6} OPEN   →  {service}")

    except socket.error:
        pass  # تجاهل الأخطاء


def resolve_target(target):
    """بتحوّل الـ domain name لـ IP address"""
    try:
        ip = socket.gethostbyname(target)
        return ip
    except socket.gaierror:
        print(f"\n  ❌ Could not resolve host: {target}")
        return None


def run_scanner(target, start_port, end_port):
    """
    الدالة الرئيسية للسكان.
    بتشغل thread لكل بورت (أسرع بكتير من واحد واحد).
    """
    global open_ports
    open_ports = []  # reset القائمة

    ip = resolve_target(target)
    if not ip:
        return

    print("\n" + "=" * 55)
    print("          🔍 SIMPLE PORT SCANNER")
    print("=" * 55)
    print(f"  Target   : {target} ({ip})")
    print(f"  Range    : Port {start_port} → {end_port}")
    print(f"  Started  : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 55)
    print("\n  Scanning...\n")

    threads = []

    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(ip, port))
        threads.append(t)
        t.start()

        # تشغيل 100 thread في نفس الوقت بس
        if len(threads) >= 100:
            for t in threads:
                t.join()
            threads = []

    # انتظر باقي الـ threads
    for t in threads:
        t.join()

    # ---- النتائج النهائية ----
    print("\n" + "=" * 55)
    print(f"  ✅ Scan Complete!")
    print(f"  Found {len(open_ports)} open port(s) out of {end_port - start_port + 1} scanned.")

    if open_ports:
        print("\n  📋 Summary of Open Ports:")
        print("  " + "-" * 35)
        open_ports.sort()  # ترتيب تصاعدي
        for port, service in open_ports:
            print(f"  Port {port:<6} →  {service}")

    print("=" * 55 + "\n")


def main():
    print("\n  Welcome to Simple Port Scanner!")
    print("  ⚠️  Only scan systems you own or have permission to test.\n")

    target = input("  Enter target (IP or domain): ").strip()

    try:
        start = int(input("  Start port [default: 1]: ").strip() or 1)
        end   = int(input("  End port   [default: 1024]: ").strip() or 1024)
    except ValueError:
        print("  ❌ Invalid port number.")
        return

    if start < 1 or end > 65535 or start > end:
        print("  ❌ Port range must be between 1 and 65535.")
        return

    run_scanner(target, start, end)


if __name__ == "__main__":
    main()

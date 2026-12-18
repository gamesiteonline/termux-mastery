# Networking

## OpenSSH Server

Termux can act as an SSH server, allowing remote administration from another device.

### Installation
```bash
pkg install openssh
```

### Configuration
Edit the sshd configuration:

```bash
pkg install nano   # or use your favourite editor
nano /data/data/com.termux/files/usr/etc/sshd_config
```

Enable login and set a port (optional):

```
Port 8022
PermitRootLogin no
```

### Start the SSH server
```bash
sshd
```

### Connect from another device
```bash
ssh -p 8022 username@127.0.0.1
```

### Android Compatibility
Works on Termux‑AX2025+. Ensure the device is on the same network or forward ports via termux‑tunnel if using external networks.

## cURL and wget

### Installation
```bash
pkg install curl wget
```

### Basic Usage
```bash
# Fetch a webpage
curl https://www.example.com

# Download a file
wget https://example.com/file.zip
```

### Android Compatibility
No extra permissions needed for basic HTTP/HTTPS requests.

## Termux:API Network Calls

Termux:API provides access to network state, Wi‑Fi, and Bluetooth.

```bash
termux-network-info
termux-wifi-connectioninfo
```

### Example: Show Wi‑Fi SSID and IP
```bash
termux-network-info
```

### Android Compatibility
Requires Termux:API package (`pkg install termux-api`).

## Termux‑tunnel (ngrok alternative)

Expose a local Termux service to the internet.

```bash
pkg install termux-tunnel
```

### Usage
```bash
termux-tunnel run --proto tcp 8080
```

The command will output a public URL that forwards to localhost:8080.

### Android Compatibility
Works on devices with Termux:API installed.

## Ping, traceroute, and network diagnostics

```bash
pkg install iputils   # provides ping, traceroute
ping -c 8.8.8.8
traceroute www.google.com
```

### Android Compatibility
Standard Linux utilities; works on most Android versions with Termux.

## References
- [OpenSSH official site](https://www.openssh.com/)
- [Termux packages](https://termux.github.io/termux-packages/)

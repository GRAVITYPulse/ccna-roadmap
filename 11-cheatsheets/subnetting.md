# IPv4 Subnetting Cheat Sheet

Your unified quick-reference guide to subnetting, CIDR notation, group sizes, and the 7 subnet attributes.

---

## 1. The Group Size Cheat Sheet (4th Octet Method)

### How to Build the Chart from Memory
1. **Group Size:** Start with `1` on the right, double moving left until you reach `128` *(right to left)*.
2. **Subnet Octet:** Subtract the Group Size (top row) from `256`.
3. **CIDR Notation:** Start at `/32` on the right and count down to `/25` *(right to left)*.

| Row | Col 1 | Col 2 | Col 3 | Col 4 | Col 5 | Col 6 | Col 7 | Col 8 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Group Size** | **128** | **64** | **32** | **16** | **8** | **4** | **2** | **1** |
| **Subnet** | **128** | **192** | **224** | **240** | **248** | **252** | **254** | **255** |
| **CIDR** | **/25** | **/26** | **/27** | **/28** | **/29** | **/30** | **/31** | **/32** |
| **3rd Octet** | **/17** | **/18** | **/19** | **/20** | **/21** | **/22** | **/23** | **/24** |
| **2nd Octet** | **/9** | **/10** | **/11** | **/12** | **/13** | **/14** | **/15** | **/16** |
| **1st Octet** | **/1** | **/2** | **/3** | **/4** | **/5** | **/6** | **/7** | **/8** |

> **3rd Octet & Below Shortcut (The Subtract-32 / +8 Rule):**
> The chart above maps directly to the **4th octet** (`/25` to `/32`). If your CIDR is in the **3rd octet (`/17`–`/24`)**, **2nd octet (`/9`–`/16`)**, or **1st octet (`/1`–`/8`)**:
> * Add **+8** (or **+16** / **+24**) to your CIDR until it lands between `/25` and `/32` to look up the **Group Size** and **Subnet Octet** value in that interesting octet *(equivalently, subtracting `32 - CIDR` gives the total host bits $n$, where total IPs $= 2^n$)*.
> * **Example (`/21`):** $21 + 8 = /29 \rightarrow$ Group Size is **8** and Subnet Octet is **248** in the **3rd octet** (`255.255.248.0`). Total host bits $= 32 - 21 = 11$ ($2^{11} = 2,048$ total IPs).

---

## 2. The 7 Subnet Attributes & Step-by-Step Method

### Definitions of the 7 Attributes
1. **Network ID:** First IP address in each Network.
2. **Broadcast IP:** Last IP address in each Network.
3. **First Host IP:** IP address *after* the Network ID (`Network ID + 1`).
4. **Last Host IP:** IP address *before* the Broadcast IP (`Broadcast IP - 1`).
5. **Next Network:** IP address *after* the Broadcast IP (`Network ID + Group Size`).
6. **# IP Addresses:** Number of IP addresses in each Network (`Group Size` for 4th octet; $2^{32 - \text{CIDR}}$ overall).
7. **CIDR / Subnet:** Converting between CIDR notation and Dotted-Decimal Subnet Mask.

### Step-by-Step Calculation Process
1. **Use given CIDR/mask to find column on Cheat Sheet:**
   * **a.** CIDR and Subnet Mask map to each other.
   * **b.** Locate **Group Size**.
   * **c.** Start at `.0` in the relevant (interesting) octet.
   * **d.** Increase by **Group Size** until you **PASS** the target IP.
2. **Number BEFORE target IP** is the **Network ID**.
3. **Number AFTER target IP** is the **Next Network**.
4. **IP address BEFORE Next Network** is the **Broadcast IP**.
5. **IP address AFTER Network ID** is the **First Host IP**.
6. **IP address BEFORE Broadcast IP** is the **Last Host IP**.
7. **Group Size is total # of IP addresses** *(don't forget to subtract 2 for usable hosts when needed: $\text{Hosts} = 2^n - 2$)*.

### Speed Tips for Counting Multiples
* **Speed Tip #1:** Group Size can be easily multiplied by `10`, then doubled or tripled as necessary (e.g., $8 \times 10 = 80$).
* **Speed Tip #2:** Every Group Size lands on `128` at some point.
* **Speed Tip #3:** Every Group Size lands on the Subnet value of the same column, and every column to the **LEFT** (e.g., multiples of `8` hit `248`, `240`, `224`, `192`, and `128`).
* **Speed Tip #4:** Start higher (like `128` or `192`) and subtract down if your target IP is near the top of the octet.

---

## 3. Worked Examples (All 7 Attributes)

### Example A: 4th Octet — `10.3.3.85 /29`
* **Lookup `/29`:** Group Size = **8** | Subnet Octet = **248** | Interesting Octet = **4th**
* **Count by 8s in 4th octet:** `.0, .8, ... .80` *(Speed Tip #1: $8 \times 10 = 80$)* $\rightarrow$ `.88` *(passes `.85`)*

| Attribute | Value | How It Was Found |
| :--- | :--- | :--- |
| **Network ID** | `10.3.3.80` | Multiple of 8 right *before* `.85` |
| **Broadcast IP** | `10.3.3.87` | IP right *before* Next Network (`.88 - 1`) |
| **First Host IP** | `10.3.3.81` | IP right *after* Network ID (`.80 + 1`) |
| **Last Host IP** | `10.3.3.86` | IP right *before* Broadcast IP (`.87 - 1`) |
| **Next Network** | `10.3.3.88` | Multiple of 8 right *after* `.85` (`.80 + 8`) |
| **# IP Addresses** | `8` (`6` usable) | Group Size = `8` ($8 - 2 = 6$ usable hosts) |
| **CIDR / Subnet** | `/29` / `255.255.255.248` | From `/29` column |

### Example B: 3rd Octet — `172.16.35.120 /21`
* **Shift CIDR to Chart:** $21 + 8 = /29 \rightarrow$ Group Size = **8** | Subnet Octet = **248** | Interesting Octet = **3rd**
* **Host Bits ($32 - \text{CIDR}$):** $32 - 21 = 11$ bits $\rightarrow 2^{11} = 2,048$ total IPs
* **Count by 8s in 3rd octet:** `.0, .8, .16, .24, .32` $\rightarrow$ `.40` *(passes `.35`)*

| Attribute | Value | How It Was Found |
| :--- | :--- | :--- |
| **Network ID** | `172.16.32.0` | `.32` in 3rd octet; host bits zeroed (`.0`) |
| **Broadcast IP** | `172.16.39.255` | IP right *before* Next Network (`172.16.40.0 - 1`) |
| **First Host IP** | `172.16.32.1` | `Network ID + 1` |
| **Last Host IP** | `172.16.39.254` | `Broadcast IP - 1` |
| **Next Network** | `172.16.40.0` | `.32 + 8 = .40` in 3rd octet |
| **# IP Addresses** | `2,048` (`2,046` usable) | $2^{32 - 21} = 2^{11} = 2,048$ ($2,048 - 2 = 2,046$ usable) |
| **CIDR / Subnet** | `/21` / `255.255.248.0` | `248` placed in the 3rd octet |

---

## 4. Complete IPv4 CIDR Reference Table

> **Special Cases:** `/31` is used for point-to-point links (2 usable hosts, no broadcast). `/32` represents a single host route (1 address).

| CIDR | Subnet Mask | Wildcard Mask | Binary Notation | Total IPs | Usable Hosts |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **/32** | 255.255.255.255 | 0.0.0.0 | `11111111.11111111.11111111.11111111` | 1 | 1 |
| **/31** | 255.255.255.254 | 0.0.0.1 | `11111111.11111111.11111111.11111110` | 2 | 2 |
| **/30** | 255.255.255.252 | 0.0.0.3 | `11111111.11111111.11111111.11111100` | 4 | 2 |
| **/29** | 255.255.255.248 | 0.0.0.7 | `11111111.11111111.11111111.11111000` | 8 | 6 |
| **/28** | 255.255.255.240 | 0.0.0.15 | `11111111.11111111.11111111.11110000` | 16 | 14 |
| **/27** | 255.255.255.224 | 0.0.0.31 | `11111111.11111111.11111111.11100000` | 32 | 30 |
| **/26** | 255.255.255.192 | 0.0.0.63 | `11111111.11111111.11111111.11000000` | 64 | 62 |
| **/25** | 255.255.255.128 | 0.0.0.127 | `11111111.11111111.11111111.10000000` | 128 | 126 |
| **/24** | 255.255.255.0 | 0.0.0.255 | `11111111.11111111.11111111.00000000` | 256 | 254 |
| **/23** | 255.255.254.0 | 0.0.1.255 | `11111111.11111111.11111110.00000000` | 512 | 510 |
| **/22** | 255.255.252.0 | 0.0.3.255 | `11111111.11111111.11111100.00000000` | 1,024 | 1,022 |
| **/21** | 255.255.248.0 | 0.0.7.255 | `11111111.11111111.11111000.00000000` | 2,048 | 2,046 |
| **/20** | 255.255.240.0 | 0.0.15.255 | `11111111.11111111.11110000.00000000` | 4,096 | 4,094 |
| **/19** | 255.255.224.0 | 0.0.31.255 | `11111111.11111111.11100000.00000000` | 8,192 | 8,190 |
| **/18** | 255.255.192.0 | 0.0.63.255 | `11111111.11111111.11000000.00000000` | 16,384 | 16,382 |
| **/17** | 255.255.128.0 | 0.0.127.255 | `11111111.11111111.10000000.00000000` | 32,768 | 32,766 |
| **/16** | 255.255.0.0 | 0.0.255.255 | `11111111.11111111.00000000.00000000` | 65,536 | 65,534 |
| **/15** | 255.254.0.0 | 0.1.255.255 | `11111111.11111110.00000000.00000000` | 131,072 | 131,070 |
| **/14** | 255.252.0.0 | 0.3.255.255 | `11111111.11111100.00000000.00000000` | 262,144 | 262,142 |
| **/13** | 255.248.0.0 | 0.7.255.255 | `11111111.11111000.00000000.00000000` | 524,288 | 524,286 |
| **/12** | 255.240.0.0 | 0.15.255.255 | `11111111.11110000.00000000.00000000` | 1,048,576 | 1,048,574 |
| **/11** | 255.224.0.0 | 0.31.255.255 | `11111111.11100000.00000000.00000000` | 2,097,152 | 2,097,150 |
| **/10** | 255.192.0.0 | 0.63.255.255 | `11111111.11000000.00000000.00000000` | 4,194,304 | 4,194,302 |
| **/9** | 255.128.0.0 | 0.127.255.255 | `11111111.10000000.00000000.00000000` | 8,388,608 | 8,388,606 |
| **/8** | 255.0.0.0 | 0.255.255.255 | `11111111.00000000.00000000.00000000` | 16,777,216 | 16,777,214 |
| **/7** | 254.0.0.0 | 1.255.255.255 | `11111110.00000000.00000000.00000000` | 33,554,432 | 33,554,430 |
| **/6** | 252.0.0.0 | 3.255.255.255 | `11111100.00000000.00000000.00000000` | 67,108,864 | 67,108,862 |
| **/5** | 248.0.0.0 | 7.255.255.255 | `11111000.00000000.00000000.00000000` | 134,217,728 | 134,217,726 |
| **/4** | 240.0.0.0 | 15.255.255.255 | `11110000.00000000.00000000.00000000` | 268,435,456 | 268,435,454 |
| **/3** | 224.0.0.0 | 31.255.255.255 | `11100000.00000000.00000000.00000000` | 536,870,912 | 536,870,910 |
| **/2** | 192.0.0.0 | 63.255.255.255 | `11000000.00000000.00000000.00000000` | 1,073,741,824 | 1,073,741,822 |
| **/1** | 128.0.0.0 | 127.255.255.255 | `10000000.00000000.00000000.00000000` | 2,147,483,648 | 2,147,483,646 |
| **/0** | 0.0.0.0 | 255.255.255.255 | `00000000.00000000.00000000.00000000` | 4,294,967,296 | N/A |

---

## 5. Octet Binary & Wildcard Reference

$$\text{Wildcard Mask} = 255.255.255.255 - \text{Subnet Mask}$$

* **Subnet Mask:** `1`s = Network bits | `0`s = Host bits
* **Wildcard Mask (ACLs, OSPF, EIGRP):** `0`s = Must match | `1`s = Can vary (ignore)

| Subnet Octet | Binary Equivalent | Wildcard Octet | Binary Equivalent |
| :---: | :---: | :---: | :---: |
| **255** | `1111 1111` | **0** | `0000 0000` |
| **254** | `1111 1110` | **1** | `0000 0001` |
| **252** | `1111 1100` | **3** | `0000 0011` |
| **248** | `1111 1000` | **7** | `0000 0111` |
| **240** | `1111 0000` | **15** | `0000 1111` |
| **224** | `1110 0000` | **31** | `0001 1111` |
| **192** | `1100 0000` | **63** | `0011 1111` |
| **128** | `1000 0000` | **127** | `0111 1111` |
| **0** | `0000 0000` | **255** | `1111 1111` |

---

## 6. IPv4 Classes, Private Ranges & VLSM Workflow

### Private IPv4 Ranges (RFC 1918)
| Prefix | Address Range | Default Mask |
| :--- | :--- | :--- |
| **10.0.0.0/8** | `10.0.0.0 – 10.255.255.255` | `255.0.0.0` |
| **172.16.0.0/12** | `172.16.0.0 – 172.31.255.255` | `255.240.0.0` |
| **192.168.0.0/16** | `192.168.0.0 – 192.168.255.255` | `255.255.0.0` |

### IPv4 Address Classes & Common Defaults
* **Class A:** `0.0.0.0 – 127.255.255.255` (Default `/8` $\rightarrow$ `255.0.0.0`)
* **Class B:** `128.0.0.0 – 191.255.255.255` (Default `/16` $\rightarrow$ `255.255.0.0`)
* **Class C:** `192.0.0.0 – 223.255.255.255` (Default `/24` $\rightarrow$ `255.255.255.0`)
* **Loopback:** `127.0.0.0/8` | **APIPA:** `169.254.0.0/16` | **Default Route:** `0.0.0.0/0`

### VLSM Checklist
1. List all host requirements and sort from **largest to smallest**.
2. Choose the smallest subnet (Group Size) where $\text{Group Size} - 2 \ge \text{Required Hosts}$.
3. Record **Network ID**, **First/Last Host**, **Broadcast IP**, and **Next Network** for each block.
4. Verify that no subnet ranges overlap.

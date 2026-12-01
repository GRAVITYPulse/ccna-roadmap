# CCNA 200-301 Comprehensive Exam Review Guide

This document organizes all reviewed practice questions, technical rationales, real-world analogies, and answer comparisons separated into **Exam 1** (first uploaded batch) and **Exam 2** (second uploaded batch).

---

# 📘 EXAM 1 REVIEWER

## Exam 1 — Answer Comparison Summary

| Question # | Question Topic | Your Selected Option | Correct Answer | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Q5** | Hidden node problem in wireless networks | Two clients cannot hear each other but both communicate with the same AP | Two clients cannot hear each other but both communicate with the same AP | ✅ Correct |
| **Q6** | Hiding an SSID for wireless security | Yes | **No** | ❌ Incorrect |
| **Q7** | Alien crosstalk | *(Unselected in image)* | Interference from neighboring cables running alongside the cable in question | ⚠️ Unanswered |
| **Q13** | RJ45 connector physical fit vs. wiring | *(Unselected in image)* | No | ⚠️ Unanswered |
| **Q14** | How LLDP/CDP helps IP phones | It encrypts all voice traffic automatically | **It advertises voice VLAN information to the phone** | ❌ Incorrect |
| **Q16** | Monitoring metric for overloaded APs | Client count per AP | Client count per AP | ✅ Correct |
| **Q17** | Recommended enterprise Wi-Fi security | WPA3 | WPA3 | ✅ Correct |
| **Q22** | Intermittent Wi-Fi disconnects in conference room | RF interference or excessive client density | RF interference or excessive client density | ✅ Correct |
| **Q25** | Fiber type experiencing modal dispersion | *(Unselected in image)* | Multimode | ⚠️ Unanswered |
| **Q31** | Purpose of an OTDR during fault isolation | *(Unselected in image)* | Locating fiber faults, bends, splices, and breaks along the length of the fiber | ⚠️ Unanswered |
| **Q33** | Tool displaying packet path to destination | traceroute/tracert | traceroute/tracert | ✅ Correct |
| **Q38** | Switching method forwarding before full frame | Store-and-Forward | **Cut-Through** | ❌ Incorrect |
| **Q40** | Fiber type with smallest core diameter | *(Unselected in image)* | Single-mode OS2 | ⚠️ Unanswered |
| **Q42** | Connectivity loss only during rainy weather | Moisture ingress into outdoor cabling, damaged outdoor cable jacketing, or water exposure in an outdoor cabinet | Moisture ingress into outdoor cabling, damaged outdoor cable jacketing, or water exposure in an outdoor cabinet | ✅ Correct |
| **Q50** | Can fiber optic cables carry power like PoE? | No | No | ✅ Correct |
| **Q60** | Strong RSSI value but poor SNR | *(Unselected in image)* | High interference or noise affecting the signal | ⚠️ Unanswered |
| **Q65** | Cause of many Wi-Fi retransmissions | Printer queue congestion | **Interference or weak signal conditions** | ❌ Incorrect |
| **Q73** | Primary purpose of a wireless site survey | Evaluate RF coverage and interference | Evaluate RF coverage and interference | ✅ Correct |
| **Q89** | Authentication server used with WPA Enterprise | RADIUS server | RADIUS server | ✅ Correct |
| **Q98** | Optical connector with push-pull locking | *(Unselected in image)* | SC | ⚠️ Unanswered |
| **Q100** | Does a trunk port always tag every frame? | No — native VLAN traffic is typically sent untagged, even on a trunk port | No — native VLAN traffic is typically sent untagged, even on a trunk port | ✅ Correct |

## Exam 1 — Detailed Question-by-Question Review

### **Question 5 of 100**
* **Question:** What causes the hidden node problem in wireless networks?
* **Your Answer:** Two clients cannot hear each other but both communicate with the same AP *(Correct)*
* **Correct Answer:** **Two clients cannot hear each other but both communicate with the same AP**
* **Technical Rationale:** In 802.11 CSMA/CA, clients perform Clear Channel Assessment (CCA) before transmitting. If Client A and Client B are on opposite sides of an Access Point (AP) separated by an obstacle or distance, neither detects the other's RF carrier, leading both to transmit simultaneously and cause frame collisions at the AP. *(Analogy: Two people speaking to a translator through separate soundproof booths—neither hears the other talking, so they constantly interrupt each other).*

### **Question 6 of 100**
* **Question:** Does hiding an SSID improve wireless security significantly?
* **Your Answer:** Yes *(Incorrect)*
* **Correct Answer:** **No**
* **Technical Rationale:** Disabling SSID broadcast only omits the network name from beacon frames. The SSID is still transmitted in cleartext within **Probe Requests**, **Probe Responses**, **Association Requests**, and **Reassociation Requests**, making it trivial to capture with any passive packet sniffer. Furthermore, clients configured to connect to a hidden SSID actively broadcast Probe Requests looking for it everywhere they go, exposing the client to Evil Twin attacks. *(Analogy: Taking the street sign off your road while still shouting your home address out loud every time you walk through town).*

### **Question 7 of 100**
* **Question:** What is alien crosstalk?
* **Your Answer:** *None selected*
* **Correct Answer:** **Interference from neighboring cables running alongside the cable in question**
* **Technical Rationale:** Unlike NEXT (Near-End Crosstalk) or FEXT (Far-End Crosstalk), which occur between wire pairs *inside* the same jacket, Alien Crosstalk (ANEXT/AFEXT) is electromagnetic interference coupled from adjacent cables bundled together in the same conduit or tray—a critical limiting factor in 10GBASE-T deployments mitigated by Cat6A shielding or increased jacket thickness. *(Analogy: Hearing a conversation through a thin apartment wall from your neighbor's unit, rather than two people talking over each other in your own living room).*

### **Question 13 of 100**
* **Question:** If an RJ45 connector fits into a port, does that guarantee it is wired correctly?
* **Your Answer:** *None selected*
* **Correct Answer:** **No**
* **Technical Rationale:** The 8P8C (RJ45) modular plug only enforces physical mechanical keying. It does not validate electrical continuity, pinout standard compliance (T568A vs. T568B), split pairs, or untwisted pair lengths, all of which can cause physical link failure, duplex mismatches, or severe attenuation despite a snug physical fit. *(Analogy: A key sliding smoothly into a lock cylinder doesn't guarantee the internal pins are cut to turn the deadbolt).*

### **Question 14 of 100**
* **Question:** How does LLDP (or CDP) help IP phones on a network?
* **Your Answer:** It encrypts all voice traffic automatically *(Incorrect)*
* **Correct Answer:** **It advertises voice VLAN information to the phone**
* **Technical Rationale:** Layer 2 discovery protocols (CDP or LLDP-MED) exchange Type-Length-Value (TLV) advertisements between the access switch and the IP phone. Specifically, the switch sends the Voice VLAN ID (VVID) and QoS parameters (CoS/DSCP) so the phone knows to tag voice frames with 802.1Q while leaving PC traffic from its integrated switch port untagged on the access VLAN. *(Analogy: A building receptionist handing a visitor a dedicated VIP badge upon entry so security automatically routes them to the express elevator instead of the general lobby).*

### **Question 16 of 100**
* **Question:** Which monitoring metric is most useful for identifying overloaded access points?
* **Your Answer:** Client count per AP *(Correct)*
* **Correct Answer:** **Client count per AP**
* **Technical Rationale:** Because Wi-Fi is a shared, half-duplex RF medium using CSMA/CA, every associated client contends for the same airtime. High client counts per AP rapidly degrade throughput due to contention overhead, beacon/management frame bloat, and lower modulation rates from distant clients. *(Analogy: Measuring the number of cars bottlenecked at a single-lane tollbooth to see if you need to open another lane).*

### **Question 17 of 100**
* **Question:** Which security protocol is currently recommended for new enterprise Wi-Fi deployments when supported?
* **Your Answer:** WPA3 *(Correct)*
* **Correct Answer:** **WPA3**
* **Technical Rationale:** WPA3-Enterprise mandates 192-bit cryptographic strength (CNSA suite) and Protected Management Frames (802.11w) by default, eliminating deauthentication/disassociation frame spoofing and offline dictionary attacks vulnerable in legacy WPA/WPA2 deployments. *(Analogy: Upgrading from a standard deadbolt that can be bumped to a biometric vault door with tamper-proof hinges).*

### **Question 22 of 100**
* **Question:** Users report intermittent Wi-Fi disconnects in a conference room. What is a likely cause?
* **Your Answer:** RF interference or excessive client density *(Correct)*
* **Correct Answer:** **RF interference or excessive client density**
* **Technical Rationale:** Conference rooms experience sudden spikes in concurrent client associations alongside non-802.11 interference (Bluetooth peripherals, wireless HDMI transmitters, adjacent co-channel APs), causing high channel utilization, frame retries, and missed keepalives/beacons that force client disassociations. *(Analogy: Trying to hold 30 simultaneous phone calls inside a small echo chamber next to a running blender).*

### **Question 25 of 100**
* **Question:** Which type of fiber experiences modal dispersion?
* **Your Answer:** *None selected*
* **Correct Answer:** **Multimode**
* **Technical Rationale:** Multimode fiber (OM1–OM5) has a large core diameter ($50\text{ }\mu\text{m}$ or $62.5\text{ }\mu\text{m}$) that allows multiple light rays (modes) to propagate at different angles. Rays bouncing at steeper angles travel a longer physical path than axial rays, arriving at the receiver at different times and spreading the optical pulse—limiting maximum distance and bandwidth. Single-mode fiber ($9\text{ }\mu\text{m}$ core) restricts propagation to a single axial mode, eliminating modal dispersion. *(Analogy: Runners starting a race simultaneously on a wide track, where those zigzagging across lanes finish later than those running straight down the center).*

### **Question 31 of 100**
* **Question:** What is an OTDR used for during fiber fault isolation?
* **Your Answer:** *None selected*
* **Correct Answer:** **Locating fiber faults, bends, splices, and breaks along the length of the fiber**
* **Technical Rationale:** An Optical Time-Domain Reflectometer (OTDR) injects high-power optical pulses into one end of a fiber strand and measures the time and intensity of Rayleigh backscattering and Fresnel reflections. By calculating the round-trip time against the glass's index of refraction, it maps exact attenuation losses and physical distances to connectors, fusion splices, macrobends, or complete breaks. *(Analogy: Underwater sonar pinging a pulse down a dark tunnel and timing the echoes to pinpoint the exact distance to a cave-in).*

### **Question 33 of 100**
* **Question:** Which tool displays the path packets take to a destination?
* **Your Answer:** traceroute/tracert *(Correct)*
* **Correct Answer:** **traceroute/tracert**
* **Technical Rationale:** `traceroute` (Linux/macOS/Cisco IOS) and `tracert` (Windows) incrementally increment the IPv4 Time-to-Live (TTL) or IPv6 Hop Limit field starting from $1$. Each Layer 3 router along the path decrements TTL to $0$, drops the packet, and returns an **ICMP Time Exceeded** message, revealing every router hop and round-trip latency to the target. *(Analogy: Mailing a series of letters where each post office stamps its location and returns the envelope after a set number of stops, letting you map the entire delivery route).*

### **Question 38 of 100**
* **Question:** Which switching method begins forwarding before the entire frame is received?
* **Your Answer:** Store-and-Forward *(Incorrect)*
* **Correct Answer:** **Cut-Through**
* **Technical Rationale:** Cut-Through switching reads only the first 6 bytes of the Ethernet header (the Destination MAC address), looks up the egress port in the CAM table, and immediately begins transmitting the frame out the egress interface while the remainder of the payload and FCS are still arriving—minimizing latency at the cost of forwarding corrupted frames. (Store-and-Forward buffers the entire frame and verifies the Frame Check Sequence before forwarding). *(Analogy: A relay runner sprinting off the moment they read the destination label on the baton, without waiting to inspect the rest of the package).*

### **Question 40 of 100**
* **Question:** Which fiber type has the smallest core diameter?
* **Your Answer:** *None selected*
* **Correct Answer:** **Single-mode OS2**
* **Technical Rationale:** Single-mode OS2 fiber uses an ultra-narrow $8\text{–}10\text{ }\mu\text{m}$ (typically $9\text{ }\mu\text{m}$) glass core to force laser light along a single longitudinal path, whereas Multimode OM3 uses a $50\text{ }\mu\text{m}$ core, OM1 uses a $62.5\text{ }\mu\text{m}$ core, and Plastic Optical Fiber (POF) typically has a $1,000\text{ }\mu\text{m}$ ($1\text{ mm}$) core. *(Analogy: A hypodermic needle compared to a drinking straw).*

### **Question 42 of 100**
* **Question:** A user reports connectivity loss only during rainy weather. What theories should you test?
* **Your Answer:** Moisture ingress into outdoor cabling, damaged outdoor cable jacketing, or water exposure in an outdoor cabinet *(Correct)*
* **Correct Answer:** **Moisture ingress into outdoor cabling, damaged outdoor cable jacketing, or water exposure in an outdoor cabinet**
* **Technical Rationale:** Water intrusion alters the dielectric constant and impedance of twisted-pair copper cables (causing massive signal attenuation and short circuits) or degrades unsealed outdoor splice enclosures and outdoor AP/switch NEMA enclosures. *(Analogy: A frayed outdoor extension cord that works fine in dry sun but trips the breaker the moment rain pools around the exposed copper).*

### **Question 50 of 100**
* **Question:** Can fiber optic cables carry electrical power like PoE?
* **Your Answer:** No *(Correct)*
* **Correct Answer:** **No**
* **Technical Rationale:** Standard fiber optic strands are constructed from dielectric silica glass or plastic and transmit modulated light pulses (photons), not electrons. Because glass is an electrical insulator, standard fiber cannot conduct DC voltage for IEEE 802.3af/at/bt Power over Ethernet (hybrid powered-fiber cables exist, but they achieve this by bundling separate copper conductors alongside the glass strands). *(Analogy: Trying to charge a phone through a glass water pipe—it carries light and fluid, not electricity).*

### **Question 60 of 100**
* **Question:** A wireless client has a strong RSSI value but poor SNR. What does this indicate?
* **Your Answer:** *None selected*
* **Correct Answer:** **High interference or noise affecting the signal**
* **Technical Rationale:** Signal-to-Noise Ratio ($\text{SNR} = \text{RSSI} - \text{Noise Floor}$ in dB) measures signal clarity relative to background RF energy. If RSSI is strong (e.g., $-55\text{ dBm}$) yet SNR is low (e.g., $10\text{ dB}$), the noise floor must be abnormally high (e.g., $-65\text{ dBm}$), indicating severe co-channel interference or non-Wi-Fi RF noise drowning out the AP's signal. *(Analogy: Someone shouting loudly right next to you, but you still can't understand them because a jet engine is roaring in the background).*

### **Question 65 of 100**
* **Question:** A wireless engineer observes many retransmissions on a Wi-Fi network. What is a likely cause?
* **Your Answer:** Printer queue congestion *(Incorrect)*
* **Correct Answer:** **Interference or weak signal conditions**
* **Technical Rationale:** In 802.11, every unicast data frame requires an explicit Layer 2 **ACK** frame from the receiver. If RF interference, co-channel contention, or low SNR corrupts either the data frame or the returning ACK, the sender assumes the frame was lost and triggers a Layer 2 retransmission. *(Analogy: Repeating your order three times at a noisy drive-thru because static kept cutting out the cashier's confirmation).*

### **Question 73 of 100**
* **Question:** What is the primary purpose of performing a wireless site survey?
* **Your Answer:** Evaluate RF coverage and interference *(Correct)*
* **Correct Answer:** **Evaluate RF coverage and interference**
* **Technical Rationale:** Passive, active, and predictive site surveys measure signal propagation, attenuation from physical walls/obstacles, channel utilization, and external RF noise sources to determine optimal AP placement, antenna selection, transmit power, and non-overlapping channel plans. *(Analogy: Testing acoustics and measuring room dimensions with a sound meter before mounting speakers in an auditorium).*

### **Question 89 of 100**
* **Question:** Which authentication server is commonly used with WPA Enterprise deployments?
* **Your Answer:** RADIUS server *(Correct)*
* **Correct Answer:** **RADIUS server**
* **Technical Rationale:** WPA2/WPA3-Enterprise utilizes **IEEE 802.1X** port-based network access control, where the Wireless LAN Controller (WLC) or AP acts as the Authenticator and forwards Extensible Authentication Protocol (EAP) credentials to a centralized **RADIUS** server (such as Cisco ISE or Windows NPS) to authenticate individual users and dynamically generate per-session encryption keys. *(Analogy: A nightclub bouncer checking your ID against a central guest-list database before issuing a unique wristband, rather than everyone sharing the same door passcode).*

### **Question 98 of 100**
* **Question:** Which optical connector has a push-pull locking mechanism?
* **Your Answer:** *None selected*
* **Correct Answer:** **SC**
* **Technical Rationale:** The **Subscriber Connector (SC)** features a square, snap-in housing with a push-pull latching mechanism (similar to LC connectors), whereas **ST** (Straight Tip) uses a twist-on bayonet locking mount, **RJ45** is a copper modular plug, and **BNC** is a coaxial bayonet connector. *(Analogy: A seatbelt buckle that clicks straight in and pulls straight out, versus a childproof medicine cap you have to push and twist like an ST connector).*

### **Question 100 of 100**
* **Question:** Does a trunk port always tag every single frame it carries?
* **Your Answer:** No — native VLAN traffic is typically sent untagged, even on a trunk port *(Correct)*
* **Correct Answer:** **No — native VLAN traffic is typically sent untagged, even on a trunk port**
* **Technical Rationale:** Under the **IEEE 802.1Q** standard, frames belonging to the configured **Native VLAN** (VLAN 1 by default on Cisco switches) are transmitted across a trunk link without inserting the 4-byte 802.1Q tag header, preserving backward compatibility with legacy devices or hubs that do not understand tagged frames. *(Analogy: Putting colored shipping labels on every box in a delivery truck except local packages, which ship in plain unmarked boxes by default).*

---
---

# 📗 EXAM 2 REVIEWER

## Exam 2 — Answer Comparison Summary

| Question # | Question Topic | Your Selected Option | Correct Answer | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Q8** | Service unavailable when unable to obtain IP | DHCP | DHCP | ✅ Correct |
| **Q10** | Optical connector with push-pull locking | ST | **SC** | ❌ Incorrect |
| **Q31** | Can a DNS problem look like an Internet outage? | Yes | Yes | ✅ Correct |
| **Q37** | Which OSI layer does DNS operate at? | Layer 3 — Network | **Layer 7 — Application** | ❌ Incorrect |
| **Q58** | DNS record mapping domain to IPv4 address | CNAME | **A** | ❌ Incorrect |
| **Q61** | Can a website work if DNS is unavailable but IP is known? | Yes | Yes | ✅ Correct |
| **Q70** | First check for "Destination Host Unreachable" | IP Configuration | IP Configuration | ✅ Correct |
| **Q94** | TCP feature preventing overwhelming receiver | Flow Control | Flow Control | ✅ Correct |
| **Q99** | What is a reverse proxy? | A DNS server that only handles reverse (PTR) lookups | **A server that accepts client requests and forwards them to one or more backend servers on the client's behalf** | ❌ Incorrect |

## Exam 2 — Detailed Question-by-Question Review

### **Question 8 of 100**
* **Question:** A user cannot obtain an IP address automatically. Which service is most likely unavailable?
* **Your Answer:** DHCP *(Correct)*
* **Correct Answer:** **DHCP**
* **Technical Rationale:** Dynamic Host Configuration Protocol (DHCP) automates IP address assignment, subnet masks, default gateways, and DNS server parameters via the 4-step **DORA** (Discover, Offer, Request, Acknowledge) broadcast/unicast handshake. If the DHCP service or DHCP relay (`ip helper-address`) fails, clients cannot dynamically lease an IPv4 address and typically fall back to an APIPA (`169.254.0.0/16`) address. *(Analogy: An automated hotel check-in kiosk going offline, leaving arriving guests without a room key).*

### **Question 10 of 100**
* **Question:** Which optical connector has a push-pull locking mechanism?
* **Your Answer:** ST *(Incorrect)*
* **Correct Answer:** **SC**
* **Technical Rationale:** The **Subscriber Connector (SC)** features a square, snap-in housing with a push-pull latching mechanism (similar to LC connectors). **ST (Straight Tip)** connectors use a round twist-on bayonet mount (which you push and twist like a BNC coaxial connector), while **RJ45** is an 8P8C copper twisted-pair connector. *(Analogy: SC clicks in and pulls out like a seatbelt buckle, whereas ST requires a push-and-twist motion like a childproof medicine bottle cap).*

### **Question 31 of 100**
* **Question:** Can a DNS problem look like an Internet outage?
* **Your Answer:** Yes *(Correct)*
* **Correct Answer:** **Yes**
* **Technical Rationale:** Almost all user-facing applications and web browsers rely on Domain Name System (DNS) resolution to translate human-readable URLs (e.g., `www.cisco.com`) into routable IP addresses before establishing a TCP/UDP connection. If DNS servers become unreachable or fail to resolve queries, users receive "Site can't be reached" errors even though underlying Layer 3 IP routing and ISP connectivity are completely intact. *(Analogy: Losing your phone's contact list—your cellular service works perfectly, but you can't call anyone because you don't know their phone numbers).*

### **Question 37 of 100**
* **Question:** Which OSI layer does DNS operate at?
* **Your Answer:** Layer 3 — Network *(Incorrect)*
* **Correct Answer:** **Layer 7 — Application**
* **Technical Rationale:** DNS is an **Application Layer (Layer 7)** protocol that provides name-resolution services directly to network applications. While DNS queries and responses are transported using Layer 4 protocols (**UDP Port 53** for standard queries and **TCP Port 53** for zone transfers/large payloads) and routed via Layer 3 IP packets, the DNS protocol itself resides at Layer 7. *(Analogy: A directory assistance operator answering your call—the telephone wires and switching centers carry the call, but the directory service happens at the human/application level).*

### **Question 58 of 100**
* **Question:** Which DNS record type maps a domain name directly to an IPv4 address?
* **Your Answer:** CNAME *(Incorrect)*
* **Correct Answer:** **A**
* **Technical Rationale:**
  * **A (Address) Record:** Maps a hostname directly to a 32-bit **IPv4** address (e.g., `example.com -> 93.184.216.34`).
  * **AAAA Record:** Maps a hostname directly to a 128-bit **IPv6** address.
  * **CNAME (Canonical Name):** Maps an alias domain name to *another domain name* (not an IP address).
  * **MX (Mail Exchange):** Specifies the mail server responsible for accepting email for a domain.
  * **TXT:** Holds arbitrary text metadata (e.g., SPF, DKIM, domain verification).
  *(Analogy: An **A** record is a street address with exact GPS coordinates, while a **CNAME** is a nickname that says "see that other person's entry").*

### **Question 61 of 100**
* **Question:** Can a website work if DNS is unavailable but the IP address is known?
* **Your Answer:** Yes *(Correct)*
* **Correct Answer:** **Yes**
* **Technical Rationale:** DNS is solely a name-to-IP resolution mechanism; it is not required to route IP packets or establish TCP/HTTP/HTTPS sessions. Entering a web server's raw IP address directly into a browser (e.g., `http://142.250.190.46`) bypasses DNS lookup completely and initiates a direct TCP handshake with the server (provided the web server doesn't rely exclusively on virtual host headers or SNI for multiple sites sharing that IP). *(Analogy: Dialing a friend's 10-digit phone number directly on the keypad when your contacts app crashes).*

### **Question 70 of 100**
* **Question:** A technician runs ping and receives "Destination Host Unreachable." What should be checked first?
* **Your Answer:** IP Configuration *(Correct)*
* **Correct Answer:** **IP Configuration**
* **Technical Rationale:** A **"Destination Host Unreachable"** ICMP message indicates that either the local host itself or an intermediate router has no valid route or ARP resolution to reach the target subnet. Checking the local device's **IP configuration** (`ipconfig` / `ip addr`)—specifically verifying the IP address, subnet mask, and default gateway—is the immediate logical step to ensure the host isn't misconfigured or operating on an isolated APIPA address. *(Analogy: Checking that you wrote the right zip code and return address on an envelope after the local post office hands it back saying "no route to address").*

### **Question 94 of 100**
* **Question:** Which TCP feature helps prevent overwhelming the receiver?
* **Your Answer:** Flow Control *(Correct)*
* **Correct Answer:** **Flow Control**
* **Technical Rationale:** TCP **Flow Control** uses the **Sliding Window** mechanism (advertised via the 16-bit *Window Size* field in the TCP header) so the receiver can dynamically inform the sender how many bytes its receive buffer can currently accept before requiring an acknowledgment. If the receiver's buffer fills up, it advertises a smaller window (or a Zero Window) to throttle the sender and prevent buffer overflow and packet drops. *(Analogy: Telling someone reading a list out loud to slow down or pause until you finish writing down the last sentence).*

### **Question 99 of 100**
* **Question:** What is a reverse proxy?
* **Your Answer:** A DNS server that only handles reverse (PTR) lookups *(Incorrect)*
* **Correct Answer:** **A server that accepts client requests and forwards them to one or more backend servers on the client's behalf**
* **Technical Rationale:** Whereas a *forward proxy* sits in front of clients to route outbound traffic on their behalf, a **reverse proxy** (such as NGINX, HAProxy, or Cloudflare) sits in front of web/application servers. It intercepts incoming client requests from the internet and distributes them to internal backend servers—providing load balancing, SSL/TLS termination, caching, DDoS protection, and hiding internal server IP addresses. *(Analogy: A corporate reception desk where visitors state who they want to meet, and the receptionist routes the request to the right back-office specialist without letting visitors wander the hallways).*
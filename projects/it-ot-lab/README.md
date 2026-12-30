# Which traffic should cross the IT/OT boundary?

I built this VirtualBox lab to test a narrow requirement. One IT host needs to read simulated process values from one OT endpoint. The firewall should restrict communication to that path.

```mermaid
flowchart TD
    IT["IT · Windows Server · AD and DNS"] --> FW["pfSense · zone boundary"]
    FW -->|TCP 5020| OT["OT · Ubuntu · PyModbus"]
    OT --- P["Simulated temperature, pressure and speed"]
```

The Windows server doubles as a test client to keep the lab small. In a plant I would separate the client role from domain services. The diagram shows the baseline. DMZ work is ongoing.

## Acceptance checks

These are expected outcomes. A test run needs timestamped evidence before it can be marked as passed.

| Source | Destination | Expected | Evidence to collect |
| --- | --- | --- | --- |
| Designated client | Simulator TCP 5020 | Allow | Successful register read and matching firewall state |
| Same client | Simulator TCP 502 | Deny | Matching firewall block log |
| Different IT client | Simulator TCP 5020 | Deny | Matching firewall block log |

Start the simulator on its configured lab port, 5020. From the designated client, read holding registers 0–2 using the lab Modbus client. Compare the returned values with the fixture below. For each negative case, correlate the client result with the firewall log. A closed port alone cannot demonstrate that the firewall blocked traffic.

| Register | Raw value | Interpretation |
| --- | ---: | --- |
| 0 | 245 | 24.5 °C |
| 1 | 320 | 3.20 bar |
| 2 | 1500 | 1,500 rpm |

## Monitoring

I also inspected Windows failed sign-in events in Security Onion. This is a separate check of host telemetry. A Windows event alone cannot establish that the sensor sees traffic crossing the IT/OT firewall.

## Scope

This case study documents the design. VM images, credentials, raw logs and firewall exports are excluded. The rule limits endpoints and ports. It does not distinguish Modbus read and write operations.

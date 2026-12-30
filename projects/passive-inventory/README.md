# Passive inventory for industrial networks

Three sources contact the same simulated PLC. Which source is missing from the asset inventory?

## Run the offline example

From this directory, use Python 3.10 or later. No dependencies, network access or packet captures are required.

```sh
python inventory.py
python -m unittest -v
```

Expected output from the first command:

```text
Review unknown source 192.0.2.99
```

The example uses documentation addresses. Two sources are listed in the inventory. The third is absent. Repeated observations of the same address produce one review item. Add the third address to KNOWN and rerun the first command to see how the inventory changes the result.

## How this fits into the larger project

```mermaid
flowchart TD
    A["Simulated PCAP"] --> B["Scapy · parse observations"]
    B --> C["SQLite · store flows"]
    D["Asset inventory"] --> E["Compare source addresses"]
    C --> E
    E --> F["Review unlisted sources"]
```

In the full lab project I use Python, Scapy and SQLite to process simulated Modbus TCP and S7comm traffic. I tested passive discovery on a simulated network of 45 devices. A separate local Ollama experiment returned structured JSON summaries. The comparison above runs independently of the model.

This folder contains a standalone reconstruction of the comparison rule only. It does not include the original parser, database or model integration. TCP port 102 alone cannot establish which application protocol was used.

## Interpreting the result

Check the capture time, asset owner and address assignments before escalating. A maintenance laptop or a stale inventory can explain the same observation. Silent devices remain invisible to this method.

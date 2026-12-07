# splayx

**A flow-level data center network simulator for load-balancing experiments.**

`splayx` is a Python library for modeling data center network topologies, generating synthetic traffic, and evaluating network load-balancing strategies.

The project focuses on reproducible experiments and comparing routing strategies under identical traffic workloads.

## Project goals

- Model common data center network topologies, starting with Leaf-Spine.
- Simulate network traffic at flow level rather than packet level.
- Evaluate load-balancing strategies such as ECMP, DLB, Flowlet Switching, Round Robin, and Packet Spraying approximations.
- Model link bandwidth, egress queues, buffer capacity, and packet-loss approximations.
- Support deterministic and reproducible experiments.
- Compare strategies using common workloads and network metrics.

## Simulation model

The initial simulation model uses:

- Fixed timestep simulation.
- Rate-based flow transmission.
- Per-directed-link egress queues.
- Tail-drop buffer management.
- Flow-level traffic abstraction.

The simulator does not aim to reproduce packet-level behavior or replace detailed network simulators.

## Installation

Development installation:

```bash
git clone https://github.com/YOUR_USERNAME/splayx.git
cd splayx

pip install -e ".[dev]"
```

## Project status

**Early development.**

The project structure and simulation architecture are being developed. Public APIs and simulation behavior may change.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

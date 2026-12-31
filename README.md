sa-munin
========

[![Build Status](https://github.com/softasap/sa-munin/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-munin/actions?query=workflow%3ACI)


Simple usage for node:

```YAML
roles:
     - {
         role: "sa-munin"
       }

```

Simple usage for master:

```YAML
roles:
     - {
         role: "sa-munin",
         munin_mode: master
       }
```

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9 (munin + munin-node from EPEL 9 — tested in master mode),
Alpine 3.19+ (munin-node from community; node mode).

Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `munin_mode` | `node` | `node` or `master` — master adds the munin package + cron machinery (cron-driven on EL: no service) |
| `munin_node_properties` | `[]` | lineinfile patches for `/etc/munin/munin-node.conf` |
| `munin_master_properties` | `[]` | lineinfile patches for `/etc/munin/munin.conf` (master mode) |
| `munin_plugins` | `[]` | node plugins enabled (symlinked from `/usr/share/munin/plugins`) |
| `munin_cron_user` | `munin` | account the master's generation runs as |

Example: tune the node port

```YAML
roles:
     - {
         role: "sa-munin",
         munin_node_properties:
           - {regexp: "^#?port .*", line: "port 4949"}
       }
```

Molecule testing
----------------

Default scenario (libvirt/KVM, local): `make molecule-libvirt`
(= `MOLECULE_TEST_ROLE=sa-munin poetry run molecule test -s default`) —
a per-mode matrix: rocky9 runs in MASTER mode (munin + munin-cron
generation artifacts asserted), ubuntu2404/debian13/alpine319 run in NODE
mode (service running+enabled, 4949/tcp listener, and the GOLD node check:
`fetch load` through the node protocol returns `load.value` lines).
Docker scenario (CI): `make molecule-docker` — geerlingguy
ubuntu2404/ubuntu2604 containers with the safe cgroup-v2 recipe, both in
node mode with the same node-mode gold.

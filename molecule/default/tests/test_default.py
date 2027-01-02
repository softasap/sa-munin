import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]).get_hosts("all")


def test_hosts_file(host):
    f = host.file("/etc/hosts")

    assert f.exists
    assert f.user == "root"
    assert f.group == "root"


def test_munin_node_installed(host):
    assert host.package("munin-node").is_installed
    assert host.file("/etc/munin/munin-node.conf").exists
    assert host.file("/usr/share/munin/plugins/load").exists


def test_munin_node_service(host):
    assert host.file("/etc/init.d/munin-node").exists or \
        host.file("/usr/lib/systemd/system/munin-node.service").exists

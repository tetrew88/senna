"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostDiffChecked import HostDiffChecked
from classes.events.hostEvents.hostStateEvents.hostUnreachable import HostUnreachable
from classes.networks.hosts.host import *

class Test_host_s(unittest.TestCase):
    """
        security testing class of the Host

            test list:
                the address is never in an event or in a text
                the address is hidden in a comparison
                a name can not write a false line in a log
                a locked class does not change
    """

    def test_security_address(self):
        host = Host(hostName="nas", hostAddress="198.51.100.7", hostPort=445)
        event = HostUnreachable(readOnly=False)
        assert event.set_target_from_host(host) == True

        for text in (str(host), repr(host), str(event), event.to_json()):
            assert "198.51.100.7" not in text

    def test_security_addresses_in_a_comparison(self):
        event = HostDiffChecked(readOnly=False)
        assert event.compare_instances(Host(hostAddress="198.51.100.7"), Host(hostAddress="198.51.100.8")) == True
        assert event.isEqual == False
        assert event.differences["hostAddress"] == {"old": "hidden", "new": "hidden"}
        assert "198.51.100" not in event.to_json()

    def test_security_name_on_several_lines(self):
        host = Host(hostName="nas", readOnly=False)

        for name in ("nas\nERROR false line", "nas\r", "a" * 101):
            with self.assertRaises(TypeError):
                host.hostName = name
        assert host.hostName == "nas"

    def test_security_locked_class(self):
        host = Host(hostName="nas")
        assert host.set_response("connected") == False
        assert host.update({"hostName": "box"}) == False

        with self.assertRaises(PermissionError):
            host.hostAddress = "198.51.100.7"
        assert (host.hostName, host.hostAddress, host.hostState) == ("nas", "", "unknown")

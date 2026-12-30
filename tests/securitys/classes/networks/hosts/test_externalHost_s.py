"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostDiffChecked import HostDiffChecked
from classes.events.hostEvents.hostStateEvents.hostDiscovered import HostDiscovered
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostDiffChecked import ExternalHostDiffChecked
from classes.networks.hosts.externalHost import *

class Test_externalHost_s(unittest.TestCase):
    """
        security testing class of the ExternalHost

            test list:
                the addresses are never in an event or in a text
                the addresses are hidden in a comparison
                a locked class does not change
    """

    def test_security_addresses(self):
        host = ExternalHost(hostName="nas", hostAddress="198.51.100.7", externalHostMacAddress="a4:2b:b0:01:02:03")
        event = HostDiscovered(readOnly=False)
        assert event.set_target_from_host(host) == True

        for text in (str(host), repr(host), str(event), event.to_json()):
            for secret in ("198.51.100.7", "a4:2b:b0:01:02:03"):
                assert secret not in text

    def test_security_addresses_in_a_comparison(self):
        for eventClass in (HostDiffChecked, ExternalHostDiffChecked):
            event = eventClass(readOnly=False)
            assert event.compare_instances(ExternalHost(hostAddress="198.51.100.7", externalHostMacAddress="a4:2b:b0:01:02:03"), ExternalHost()) == True

            for name in ["hostAddress", "externalHostMacAddress"]:
                assert event.differences[name] == {"old": "hidden", "new": "hidden"}
            for secret in ("198.51.100.7", "a4:2b:b0:01:02:03"):
                assert secret not in event.to_json()

    def test_security_locked_class(self):
        host = ExternalHost(hostName="nas")
        data = host.to_dict()
        assert host.set_response("connected") == False
        assert host.update({"hostName": "box"}) == False
        assert host.from_dict(data) == False
        assert host.to_dict() == data

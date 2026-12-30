"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostDiffChecked import HostDiffChecked
from classes.events.hostEvents.hostStateEvents.hostDiscovered import HostDiscovered
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostDiffChecked import SennaHostDiffChecked
from classes.networks.hosts.sennaHost import *

class Test_sennaHost_s(unittest.TestCase):
    """
        security testing class of the SennaHost

            test list:
                the addresses are never in an event or in a text
                the addresses are hidden in a comparison
                a locked class does not change
    """

    def test_security_addresses(self):
        host = SennaHost(hostName="nas", hostAddress="198.51.100.7")
        event = HostDiscovered(readOnly=False)
        assert event.set_target_from_host(host) == True

        for text in (str(host), repr(host), str(event), event.to_json()):
            for secret in ("198.51.100.7",):
                assert secret not in text

    def test_security_addresses_in_a_comparison(self):
        for eventClass in (HostDiffChecked, SennaHostDiffChecked):
            event = eventClass(readOnly=False)
            assert event.compare_instances(SennaHost(hostAddress="198.51.100.7"), SennaHost()) == True

            for name in ["hostAddress"]:
                assert event.differences[name] == {"old": "hidden", "new": "hidden"}
            for secret in ("198.51.100.7",):
                assert secret not in event.to_json()

    def test_security_locked_class(self):
        host = SennaHost(hostName="nas")
        data = host.to_dict()
        assert host.set_response("connected") == False
        assert host.update({"hostName": "box"}) == False
        assert host.from_dict(data) == False
        assert host.to_dict() == data

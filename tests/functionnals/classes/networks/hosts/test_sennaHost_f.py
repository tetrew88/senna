"""extra import"""
import unittest

"""core imports"""
from classes.networks.hosts.sennaHost import *
from classes.registries.classRegistry import ClassRegistry

class RoomSennaHost(SennaHost):
    """
        example of mod: a computer which knows its room
    """
    @property
    def room(self):
        return self.extraData.get("room", "")


class Test_sennaHost_f(unittest.TestCase):
    """
        functional testing class of the SennaHost

            test scenarios:
                1. The informations of a computer are saved, then loaded
                2. A mod adds the room of the computers
                3. The registry finds the class from its name
    """

    def test_functional_saved_host(self):
        host = SennaHost(hostName="nas", hostAddress="198.51.100.7", readOnly=False)
        assert host.set_response("connected", 0.01) == True
        loaded = SennaHost.__init_from_bytes__(host.to_bytes())
        assert loaded == host
        assert loaded.uuid == host.uuid

    def test_functional_host_of_a_mod(self):
        host = RoomSennaHost(hostName="tv", extraData={"room": "kitchen"})
        loaded = RoomSennaHost.__init_from_json__(host.to_json())
        assert type(loaded) is RoomSennaHost
        assert loaded.room == "kitchen"

    def test_functional_registry(self):
        host = SennaHost(hostName="nas")
        assert ClassRegistry().create_instance_from_dict(host.to_dict(), "SennaHost", awaitedClass=Host) == host

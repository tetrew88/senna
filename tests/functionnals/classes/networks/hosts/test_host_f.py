"""extra import"""
import unittest

"""core imports"""
from classes.networks.hosts.host import *
from tests.commons.testHelpers.testConnections import *

class PrinterHost(Host):
    """
        example of mod: a computer which knows its room
    """
    @property
    def room(self):
        return self.extraData.get("room", "")


class Test_host_f(ConnectionTests, unittest.TestCase):
    """
        functional testing class of the Host

            heritage:
                ConnectionTests

            test scenarios:
                1. The real answer of a program is written in the host, then its absence
                2. The informations of a computer are saved, then loaded
                3. A mod adds the room of the computers
    """

    def test_functional_real_answer(self):
        listener, port = self.open_listener()
        host = Host(hostName="nas", hostAddress="127.0.0.1", hostPort=port, readOnly=False)

        answer = NetworkTool.get_host_response(host.hostAddress, host.hostPort)
        assert host.set_response(answer["state"], answer["responseTime"]) == True
        assert host.hostConnectionState == "connected"
        assert 0 <= host.hostResponseTime < 5

        answer = NetworkTool.get_host_response(host.hostAddress, self.get_closed_port(), 5)
        assert host.set_response(answer["state"], answer["responseTime"]) == True
        assert (host.hostConnectionState, host.hostResponseTime) == ("refused", -1.0)

    def test_functional_saved_host(self):
        host = Host(hostName="nas", hostAddress="nas.local", hostPort=445, readOnly=False)
        host.set_response("connected", 0.01)
        loaded = Host.__init_from_bytes__(host.to_bytes())

        assert loaded == host
        assert loaded.uuid == host.uuid
        assert loaded.hostLastResponseDatetime == host.hostLastResponseDatetime

    def test_functional_host_of_a_mod(self):
        host = PrinterHost(hostName="printer", extraData={"room": "office"})
        loaded = PrinterHost.__init_from_json__(host.to_json())
        assert type(loaded) is PrinterHost
        assert loaded.room == "office"

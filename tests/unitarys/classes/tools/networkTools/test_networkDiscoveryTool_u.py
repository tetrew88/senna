"""extra import"""
import json
import unittest
from types import SimpleNamespace
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testDiscoveries import *

LINUX_TEXT = """IP address       HW type     Flags       HW address            Mask     Device
192.0.2.1        0x1         0x2         A4:2B:B0:01:02:03     *        eth0
192.0.2.5        0x1         0x0         a4:2b:b0:01:02:05     *        eth0
192.0.2.6        0x1         0x2         00:00:00:00:00:00     *        eth0
bad              0x1         0x2         a4:2b:b0:01:02:07     *        eth0
short line
"""

WINDOWS_TEXT = """
Interface : 192.0.2.10 --- 0xb
  Adresse Internet      Adresse physique      Type
  192.0.2.1             a4-2b-b0-01-02-03     dynamique
  192.0.2.255           ff-ff-ff-ff-ff-ff     statique
  224.0.0.22            01-00-5e-00-00-16     statique
  999.0.2.1             a4-2b-b0-01-02-04     dynamique
"""

MACOS_TEXT = """box.home (192.0.2.1) at a4:2b:b0:1:2:3 on en0 ifscope [ethernet]
? (192.0.2.7) at (incomplete) on en0 ifscope [ethernet]
"""

class Test_networkDiscoveryTool_u(DiscoveryTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NetworkDiscoveryTool

            heritage:
                DiscoveryTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation with bad values
                find_hosts
                find_hosts with bad values
                find_hosts with a program which announces itself without pause
                find_senna_hosts and find_senna_host
                find_external_hosts
                find_external_hosts without network
                get_local_networks
                get_searched_addresses
                get_neighbors
                get_host_names
                is methods
                send_announcement
                send_announcement on several networks
                repeat_announcements
                start_listening_announcements
                receive_announcement
                errors of the port during receive_announcement
                create_announcement
                read_announcement
                wake_up_addresses
                find_host_name
    """

    coreClass = NetworkDiscoveryTool

    def setUp(self):
        self.isolate_discovery()
        self.instance = NetworkDiscoveryTool(id=1, readOnly=False, toolConfig={"room": "kitchen"}, description="testDescription", tags=["testTag"])

    def create_packet(self, name: str = "homeServer", **attributes):
        values = {"role": "server", "port": 25050, "secretKey": self.secretKey, "address": "127.0.0.1"} | attributes

        return NetworkDiscoveryTool.create_announcement(name, **values)

    def open_listener(self):
        listener = NetworkDiscoveryTool.start_listening_announcements()
        self.addCleanup(NetworkDiscoveryTool.close_connection, listener)
        assert listener is not None

        return listener

    def test_class_conformity(self):
        assert isinstance(self.instance, NetworkTool)
        assert (self.instance.toolName, self.instance.toolType, self.instance.classType, self.instance.className) == ("NetworkDiscoveryTool", "networkDiscoveryTool", "NetworkDiscoveryTool", "NetworkDiscoveryTool")
        assert self.instance.isConform == True

    def test_creation_with_bad_values(self):
        with self.assertRaises(TypeError):
            NetworkDiscoveryTool(toolId="bad")

    """find methods"""
    def test_find_hosts(self):
        def find_external_hosts():
            # the announcements arrive during the search of the other computers
            for packet in (self.create_packet("kitchen", role="client", port=-1), self.create_packet(), self.create_packet()):
                self.send_packet(packet)

            return [self.create_external_host("192.0.2.1", "box"), self.create_external_host("127.0.0.1")]

        self.replace(NetworkDiscoveryTool, "find_external_hosts", find_external_hosts)
        hosts = NetworkDiscoveryTool.find_hosts(self.secretKey, 0.2)
        assert [(type(host), host.hostName) for host in hosts] == [(SennaHost, "homeServer"), (SennaHost, "kitchen"), (ExternalHost, "box")]

        # without key, the computers of the programs are external computers
        assert [host.hostAddress for host in NetworkDiscoveryTool.find_hosts()] == ["192.0.2.1", "127.0.0.1"]

    def test_find_hosts_with_bad_values(self):
        self.replace(NetworkDiscoveryTool, "find_external_hosts", lambda: [self.create_external_host("192.0.2.1")])
        assert NetworkDiscoveryTool.find_hosts(self.secretKey, 0) == []

        self.replace(NetworkDiscoveryTool, "start_listening_announcements", lambda: None)
        assert len(NetworkDiscoveryTool.find_hosts(self.secretKey, 0.01)) == 1

    def test_find_hosts_without_pause(self):
        host = SennaHost(hostName="homeServer", hostAddress="127.0.0.1")
        self.replace(networkDiscoveryToolModule, "NETWORK_DISCOVERY_DURATION", 0.05)
        self.replace(NetworkDiscoveryTool, "find_external_hosts", lambda: [])
        self.replace(NetworkDiscoveryTool, "receive_announcement", lambda listener, secretKey, timeout: host)
        assert NetworkDiscoveryTool.find_hosts(self.secretKey, 0.01) == [host]

    def test_find_senna_hosts_and_find_senna_host(self):
        stopRequest = threading.Event()
        self.addCleanup(stopRequest.set)

        for name, role in (("kitchen", "client"), ("homeServer", "server")):
            threading.Thread(target=NetworkDiscoveryTool.repeat_announcements, args=(name, role, 25050, self.secretKey, "0.0.0.0", stopRequest), daemon=True).start()

        hosts = NetworkDiscoveryTool.find_senna_hosts(self.secretKey, 1)
        assert [(host.hostName, host.sennaHostRole) for host in hosts] == [("homeServer", "server"), ("kitchen", "client")]

        host = NetworkDiscoveryTool.find_senna_host("homeServer", self.secretKey, 10)
        assert (host.hostName, host.hostAddress, host.hostPort, host.hostState, host.readOnly) == ("homeServer", "127.0.0.1", 25050, "reachable", False)
        assert host.hostLastResponseDatetime is not None

        assert NetworkDiscoveryTool.find_senna_host("unknown", self.secretKey, 0.1) is None
        assert NetworkDiscoveryTool.find_senna_hosts("other" * 10, 0.1) == []

        for secretKey, duration in (("short", 1), (self.secretKey, 0)):
            assert NetworkDiscoveryTool.find_senna_hosts(secretKey, duration) == []
            assert NetworkDiscoveryTool.find_senna_host("homeServer", secretKey, duration) is None

        self.replace(NetworkDiscoveryTool, "start_listening_announcements", lambda: None)
        assert NetworkDiscoveryTool.find_senna_hosts(self.secretKey, 1) == []
        assert NetworkDiscoveryTool.find_senna_host("homeServer", self.secretKey, 1) is None

    def test_find_external_hosts(self):
        network = ipaddress.IPv4Network("203.0.113.0/24")
        self.networks = [{"address": "203.0.113.10", "network": network}, {"address": "203.0.113.11", "network": network}]
        triedAddresses = []
        neighbors = {"203.0.113.20": "a4:2b:b0:01:02:04", "203.0.113.3": "a4:2b:b0:01:02:03"}

        # refused: another network, this computer, first and last addresses of the network
        others = {"198.51.100.7": "a4:2b:b0:01:02:05", "203.0.113.10": "a4:2b:b0:01:02:06", "203.0.113.11": "a4:2b:b0:01:02:07", "203.0.113.0": "a4:2b:b0:01:02:08", "203.0.113.255": "a4:2b:b0:01:02:09"}
        self.replace(NetworkDiscoveryTool, "wake_up_addresses", lambda ownAddress, addresses: triedAddresses.append((ownAddress, len(addresses))))
        self.replace(NetworkDiscoveryTool, "get_neighbors", lambda: neighbors | others)
        self.replace(NetworkDiscoveryTool, "get_host_names", lambda addresses: {"203.0.113.3": "box"})

        hosts = NetworkDiscoveryTool.find_external_hosts()
        assert triedAddresses == [("203.0.113.10", 253), ("203.0.113.11", 253)]
        assert [(host.hostAddress, host.hostName, host.externalHostMacAddress) for host in hosts] == [("203.0.113.3", "box", "a4:2b:b0:01:02:03"), ("203.0.113.20", "", "a4:2b:b0:01:02:04")]
        assert (hosts[0].hostState, hosts[0].hostPort, hosts[0].readOnly) == ("reachable", -1, False)

        assert [host.hostName for host in NetworkDiscoveryTool.find_external_hosts(findNames=False)] == ["", ""]

    def test_find_external_hosts_without_network(self):
        self.networks = []
        assert NetworkDiscoveryTool.find_external_hosts() == []

    """get methods"""
    def test_get_local_networks(self):
        def card(address, netmask, family=socket.AF_INET):
            return SimpleNamespace(family=family, address=address, netmask=netmask)

        cards = {
            "loopback": [card("127.0.0.1", "255.0.0.0")],
            "cable": [card("fe80::1", None, socket.AF_INET6), card("192.168.1.10", "255.255.255.0")],
            "off": [card("192.168.2.10", "255.255.255.0")],
            "internet": [card("8.8.8.8", "255.255.255.0")],
            "vpn": [card("10.0.0.2", "255.255.255.255")],
            "without mask": [card("10.0.0.3", None)],
            "unknown": [card("192.168.3.10", "255.255.255.0")]
        }
        status = {name: SimpleNamespace(isup=name != "off") for name in cards if name != "unknown"}

        # the real method, not the one of the tests
        mock.patch.stopall()

        with mock.patch.object(psutil, "net_if_addrs", return_value=cards), mock.patch.object(psutil, "net_if_stats", return_value=status):
            assert NetworkDiscoveryTool.get_local_networks() == [{"address": "192.168.1.10", "network": ipaddress.IPv4Network("192.168.1.0/24")}]

        with mock.patch.object(psutil, "net_if_addrs", side_effect=OSError):
            assert NetworkDiscoveryTool.get_local_networks() == []

        assert isinstance(NetworkDiscoveryTool.get_local_networks(), list)

    def test_get_searched_addresses(self):
        small = {"address": "192.168.1.1", "network": ipaddress.IPv4Network("192.168.1.0/30")}
        assert NetworkDiscoveryTool.get_searched_addresses(small) == ["192.168.1.2"]

        big = {"address": "10.1.2.3", "network": ipaddress.IPv4Network("10.0.0.0/8")}
        addresses = NetworkDiscoveryTool.get_searched_addresses(big)
        assert len(addresses) == 253
        assert (addresses[0], addresses[-1]) == ("10.1.2.1", "10.1.2.254")

    def test_get_neighbors(self):
        awaited = {"192.0.2.1": "a4:2b:b0:01:02:03"}

        with mock.patch.object(platform, "system", return_value="Linux"):
            with mock.patch("builtins.open", mock.mock_open(read_data=LINUX_TEXT)):
                assert NetworkDiscoveryTool.get_neighbors() == awaited
            with mock.patch("builtins.open", side_effect=OSError):
                assert NetworkDiscoveryTool.get_neighbors() == {}

        for system, text, command in (("Windows", WINDOWS_TEXT, "arp.exe"), ("Darwin", MACOS_TEXT, "/usr/sbin/arp")):
            with mock.patch.object(platform, "system", return_value=system):
                # \xe9: letter with an accent written by an old Windows
                with mock.patch.object(subprocess, "run", return_value=SimpleNamespace(stdout=b"\xe9" + text.encode())) as run:
                    assert NetworkDiscoveryTool.get_neighbors() == awaited
                    assert run.call_args.args[0][0].endswith(command)
                with mock.patch.object(subprocess, "run", side_effect=subprocess.TimeoutExpired("arp", 10)):
                    assert NetworkDiscoveryTool.get_neighbors() == {}

    def test_get_host_names(self):
        endRequest = threading.Event()
        self.addCleanup(endRequest.set)

        def find_host_name(address):
            if address == "192.0.2.2":
                endRequest.wait(30)

            return f"computer {address[-1]}"

        self.replace(NetworkDiscoveryTool, "find_host_name", find_host_name)
        assert NetworkDiscoveryTool.get_host_names(["192.0.2.1", "192.0.2.2"], 0.5) == {"192.0.2.1": "computer 1", "192.0.2.2": ""}
        assert NetworkDiscoveryTool.get_host_names([]) == {}
        assert NetworkDiscoveryTool.get_host_names(["192.0.2.1"], 0) == {"192.0.2.1": ""}

    """is methods"""
    def test_is_methods(self):
        for address in ("127.0.0.1", "127.0.0.5", "::1", "localhost"):
            assert NetworkDiscoveryTool.is_local_address(address) == True, address
        for address in ("0.0.0.0", "192.168.1.10", "raspberry.local", "", None):
            assert NetworkDiscoveryTool.is_local_address(address) == False, address

        assert NetworkDiscoveryTool.is_computer_mac_address("a4:2b:b0:01:02:03") == True
        for macAddress in ("00:00:00:00:00:00", "ff:ff:ff:ff:ff:ff", "01:00:5e:00:00:16", "bad", None):
            assert NetworkDiscoveryTool.is_computer_mac_address(macAddress) == False, macAddress

    """announcement methods"""
    def test_send_announcement(self):
        listener = self.open_listener()
        assert NetworkDiscoveryTool.send_announcement("homeServer", "server", 25050, self.secretKey) == True
        assert NetworkDiscoveryTool.receive_announcement(listener, self.secretKey, 5).hostName == "homeServer"

        assert NetworkDiscoveryTool.send_announcement("", "server", 25050, self.secretKey) == False
        self.networks = []
        assert NetworkDiscoveryTool.send_announcement("homeServer", "server", 25050, self.secretKey) == False

    def test_send_announcement_on_several_networks(self):
        # the first network is cut: this computer does not have its address
        self.networks = [{"address": "203.0.113.10", "network": ipaddress.IPv4Network("203.0.113.0/24")}, *self.networks]
        listener = self.open_listener()

        with mock.patch.object(NetworkDiscoveryTool, "create_announcement", side_effect=NetworkDiscoveryTool.create_announcement) as createAnnouncement:
            assert NetworkDiscoveryTool.send_announcement("homeServer", "server", 25050, self.secretKey) == True
            assert createAnnouncement.call_count == 2

            # the program only listens on one address: it is not announced on the other networks
            assert NetworkDiscoveryTool.send_announcement("homeServer", "server", 25050, self.secretKey, "127.0.0.1") == True
            assert createAnnouncement.call_count == 3
            assert NetworkDiscoveryTool.send_announcement("homeServer", "server", 25050, self.secretKey, "203.0.113.10") == False
            assert NetworkDiscoveryTool.send_announcement("homeServer", "server", 25050, self.secretKey, "::") == False

        assert NetworkDiscoveryTool.receive_announcement(listener, self.secretKey, 5).hostAddress == "127.0.0.1"

    def test_repeat_announcements(self):
        stopRequest = threading.Event()
        announcements = []

        def send_announcement(*arguments):
            announcements.append(arguments)
            if len(announcements) == 3:
                stopRequest.set()

        self.replace(NetworkDiscoveryTool, "send_announcement", send_announcement)
        assert NetworkDiscoveryTool.repeat_announcements("homeServer", "server", 25050, self.secretKey, "0.0.0.0", stopRequest) is None
        assert announcements == [("homeServer", "server", 25050, self.secretKey, "0.0.0.0")] * 3

    def test_start_listening_announcements(self):
        # two programs of the same computer can listen
        assert self.open_listener().getsockname()[1] == self.discoveryPort
        assert self.open_listener().getsockname()[1] == self.discoveryPort

        # the option of macOS does not exist on Windows
        with mock.patch.object(platform, "system", return_value="Darwin"), mock.patch.object(socket, "SO_REUSEPORT", socket.SO_REUSEADDR, create=True):
            self.open_listener()

        with mock.patch.object(networkDiscoveryToolModule, "NETWORK_DISCOVERY_PORT", 70000):
            assert NetworkDiscoveryTool.start_listening_announcements() is None

    def test_receive_announcement(self):
        listener = self.open_listener()

        # the bad data are ignored: the good one is received after them
        for packet in (b"", b"bad", b"0" * 1401, self.create_packet(secretKey="other" * 10), self.create_packet()):
            self.send_packet(packet)
        assert NetworkDiscoveryTool.receive_announcement(listener, self.secretKey, 5).hostName == "homeServer"
        assert NetworkDiscoveryTool.receive_announcement(listener, self.secretKey, 0.05) is None

        assert NetworkDiscoveryTool.receive_announcement(listener, self.secretKey, 0) is None
        assert NetworkDiscoveryTool.receive_announcement(None, self.secretKey, 5) is None
        NetworkDiscoveryTool.close_connection(listener)
        assert NetworkDiscoveryTool.receive_announcement(listener, self.secretKey, 5) is None

    def test_receive_announcement_with_errors(self):
        class DamagedListener(socket.socket):
            """
                port which gives an error at each reception
            """
            errorCount = 0

            def recvfrom(self, size):
                self.errorCount += 1

                if self.errorCount == 2:
                    self.close()
                raise OSError("message too long")

        listener = DamagedListener(socket.AF_INET, socket.SOCK_DGRAM)
        self.addCleanup(listener.close)
        start = time.monotonic()
        assert NetworkDiscoveryTool.receive_announcement(listener, self.secretKey, 30) is None
        assert listener.errorCount == 2
        assert time.monotonic() - start < 20

    def test_create_announcement(self):
        packet = self.create_packet()
        assert len(packet) <= 1400
        host = NetworkDiscoveryTool.read_announcement(packet, "127.0.0.1", self.secretKey)
        assert (host.hostPort, host.sennaHostRole, host.sennaHostComputerName) == (25050, "server", socket.gethostname())

        # longest names, with letters which need several bytes
        assert len(self.create_packet("é" * 100, role="é" * 100)) <= 1400
        assert self.create_packet("\U0001F600" * 100, role="\U0001F600" * 100) == b""

        for values in ({"name": ""}, {"name": "a\nb"}, {"name": None}, {"role": 1}, {"port": 0}, {"secretKey": "short"}, {"address": "raspberry.local"}, {"address": ""}):
            assert self.create_packet(**values) == b"", values

        with mock.patch.object(socket, "gethostname", return_value="bad\nname"):
            assert NetworkDiscoveryTool.read_announcement(self.create_packet(), "127.0.0.1", self.secretKey).sennaHostComputerName == ""

    def test_read_announcement(self):
        def encrypt(**changes):
            data = {"type": "sennaAnnouncement", "name": "homeServer", "role": "server", "port": 25050, "computerName": "", "address": "127.0.0.1", "datetime": datetime.now(timezone.utc).isoformat()} | changes
            return EncryptionTool.encrypt_data(json.dumps(data).encode(), self.secretKey)

        assert NetworkDiscoveryTool.read_announcement(encrypt(), "127.0.0.1", self.secretKey) is not None

        for changes in ({"type": "message"}, {"name": ""}, {"name": "a\nb"}, {"port": 0}, {"role": None}, {"address": "192.0.2.1"}, {"datetime": "bad"}, {"datetime": "2026-01-01T00:00:00"}, {"datetime": None}):
            assert NetworkDiscoveryTool.read_announcement(encrypt(**changes), "127.0.0.1", self.secretKey) is None, changes

        for data in (b"", None, EncryptionTool.encrypt_data(b"[]", self.secretKey), EncryptionTool.encrypt_data(b"\xff", self.secretKey)):
            assert NetworkDiscoveryTool.read_announcement(data, "127.0.0.1", self.secretKey) is None

        # 5 minutes of difference between the clocks are accepted, before or after
        with freeze_time("2026-01-01 12:00:00"):
            packet = self.create_packet()
        for hour, isAccepted in (("12:04:59", True), ("12:05:01", False), ("11:55:01", True), ("11:54:59", False)):
            with freeze_time(f"2026-01-01 {hour}"):
                assert (NetworkDiscoveryTool.read_announcement(packet, "127.0.0.1", self.secretKey) is not None) == isAccepted, hour

    """search protection methods"""
    def test_wake_up_addresses(self):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as receiver:
            receiver.bind(("127.0.0.1", 0))
            receiver.settimeout(5)
            self.replace(networkDiscoveryToolModule, "NETWORK_SEARCH_PORT", receiver.getsockname()[1])

            # an address which can not be tried does not prevent the other ones
            assert NetworkDiscoveryTool.wake_up_addresses("127.0.0.1", ["bad address"] * 32 + ["127.0.0.1"]) is None
            assert receiver.recvfrom(10)[0] == b""

        # network cut
        assert NetworkDiscoveryTool.wake_up_addresses("203.0.113.10", ["127.0.0.1"]) is None

    def test_find_host_name(self):
        with mock.patch.object(socket, "gethostbyaddr") as getHostByAddress:
            for foundName, name in (("box.home", "box.home"), ("192.0.2.1", ""), ("192.0.2.1.home", ""), ("bad\nname", "")):
                getHostByAddress.return_value = (foundName, [], [])
                assert NetworkDiscoveryTool.find_host_name("192.0.2.1") == name

            getHostByAddress.side_effect = socket.herror
            assert NetworkDiscoveryTool.find_host_name("192.0.2.1") == ""

"""extra import"""
import json
import sys
import unittest
from types import SimpleNamespace
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import psutil

class Test_processorTool_u(unittest.TestCase):
    """
        testing class of the ProcessorTool

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                get_processor_name
                read_windows_processor_name
                read_linux_processor_name
                read_raspberry_processor_name
                read_macos_processor_name
                get_processor_core_count
                get_processor_thread_count
                get_processor_frequencies
                get_processor_usage_percentage
                get_processor_usage_by_thread
                get_processor_temperature
                get_processor_informations
    """

    def setUp(self):
        self.processorTool = ProcessorTool(
            id=1,
            toolId=12,
            toolName="test tool",
            toolVersion="1.2.0",
            toolConfig={"option": {"level": 1}},
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["testTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def test_class_conformity(self):
        assert isinstance(self.processorTool, ProcessorTool)
        assert isinstance(self.processorTool, Tool)
        assert isinstance(self.processorTool, MainClass)
        assert self.processorTool.isConform == True

    def test_creation(self):
        defaultTool = ProcessorTool()
        assert defaultTool.readOnly == True
        assert defaultTool.classType == "ProcessorTool"
        assert defaultTool.className == "ProcessorTool"
        assert defaultTool.toolType == "processorTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            ProcessorTool(toolId="bad_int")

    """init methods tests"""
    def test__init_from_dict__(self):
        createdTool = ProcessorTool.__init_from_dict__(self.processorTool.to_dict())
        assert isinstance(createdTool, ProcessorTool)
        assert createdTool == self.processorTool
        assert createdTool.toolConfig == {"option": {"level": 1}}

        with self.assertRaises(TypeError):
            ProcessorTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorTool.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdTool = ProcessorTool.__init_from_json__(self.processorTool.to_json())
        assert isinstance(createdTool, ProcessorTool)
        assert createdTool == self.processorTool

        with self.assertRaises(TypeError):
            ProcessorTool.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            ProcessorTool.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdTool = ProcessorTool.__init_from_bytes__(self.processorTool.to_bytes())
        assert isinstance(createdTool, ProcessorTool)
        assert createdTool == self.processorTool

        with self.assertRaises(TypeError):
            ProcessorTool.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            ProcessorTool.__init_from_bytes__(b"\xff\xfe")

    """identity methods tests"""
    def test_get_processor_name(self):
        with mock.patch("platform.processor", return_value="technical name"):
            with mock.patch("platform.system", return_value="Windows"):
                with mock.patch.object(ProcessorTool, "read_windows_processor_name", return_value="Windows processor"):
                    assert ProcessorTool.get_processor_name() == "Windows processor"

                with mock.patch.object(ProcessorTool, "read_windows_processor_name", return_value=""):
                    assert ProcessorTool.get_processor_name() == "technical name"

            with mock.patch("platform.system", return_value="Linux"):
                with mock.patch.object(ProcessorTool, "read_linux_processor_name", return_value="Linux processor"):
                    assert ProcessorTool.get_processor_name() == "Linux processor"

            with mock.patch("platform.system", return_value="Darwin"):
                with mock.patch.object(ProcessorTool, "read_macos_processor_name", return_value="macOS processor"):
                    assert ProcessorTool.get_processor_name() == "macOS processor"

            # system not known by the tool
            with mock.patch("platform.system", return_value="FreeBSD"):
                assert ProcessorTool.get_processor_name() == "technical name"

        # no name given by the system: type of machine
        with mock.patch("platform.system", return_value="FreeBSD"), mock.patch("platform.processor", side_effect=OSError):
            with mock.patch("platform.machine", return_value="aarch64"):
                assert ProcessorTool.get_processor_name() == "aarch64"

            with mock.patch("platform.machine", side_effect=OSError):
                assert ProcessorTool.get_processor_name() == ""

    def test_read_windows_processor_name(self):
        # false registry: the test can also be done on Linux and macOS
        falseRegistry = mock.MagicMock()
        falseRegistry.QueryValueEx.return_value = ("  Test Processor 3000  ", 1)

        with mock.patch.dict(sys.modules, {"winreg": falseRegistry}):
            assert ProcessorTool.read_windows_processor_name() == "Test Processor 3000"

        falseRegistry.OpenKey.side_effect = OSError

        with mock.patch.dict(sys.modules, {"winreg": falseRegistry}):
            assert ProcessorTool.read_windows_processor_name() == ""

        # None: the module does not exist
        with mock.patch.dict(sys.modules, {"winreg": None}):
            assert ProcessorTool.read_windows_processor_name() == ""

    def test_read_linux_processor_name(self):
        with mock.patch.object(OperatingSystemTool, "read_system_file", return_value="processor : 0\nmodel name : Test Processor: 3000\nmodel name : other"):
            assert ProcessorTool.read_linux_processor_name() == "Test Processor: 3000"

        with mock.patch.object(OperatingSystemTool, "read_system_file", return_value="processor : 0"):
            assert ProcessorTool.read_linux_processor_name() == ""

            # 64 bits system of a Raspberry Pi
            with mock.patch.object(ProcessorTool, "read_raspberry_processor_name", return_value="BCM2712"):
                assert ProcessorTool.read_linux_processor_name() == "BCM2712"

    def test_read_raspberry_processor_name(self):
        with mock.patch.object(OperatingSystemTool, "read_system_file", return_value="raspberrypi,5-model-b\x00brcm,bcm2712\x00"):
            assert ProcessorTool.read_raspberry_processor_name() == "BCM2712"

        for content in ["", "raspberrypi,5-model-b", "otherbrand,card\x00brcm,bcm2712"]:
            with mock.patch.object(OperatingSystemTool, "read_system_file", return_value=content):
                assert ProcessorTool.read_raspberry_processor_name() == ""

    def test_read_macos_processor_name(self):
        # false command: the test can also be done on Windows and Linux
        with mock.patch("subprocess.run", return_value=SimpleNamespace(returncode=0, stdout=b"Test Processor M3\n")) as command:
            assert ProcessorTool.read_macos_processor_name() == "Test Processor M3"
            assert command.call_args.kwargs["timeout"] == MACOS_COMMAND_TIMEOUT

        with mock.patch("subprocess.run", return_value=SimpleNamespace(returncode=1, stdout=b"error")):
            assert ProcessorTool.read_macos_processor_name() == ""

        with mock.patch("subprocess.run", side_effect=OSError):
            assert ProcessorTool.read_macos_processor_name() == ""

    def test_get_processor_core_count(self):
        with mock.patch.object(psutil, "cpu_count", return_value=8) as countMethod:
            assert ProcessorTool.get_processor_core_count() == 8
            countMethod.assert_called_once_with(logical=False)

        with mock.patch.object(psutil, "cpu_count", return_value=None):
            assert ProcessorTool.get_processor_core_count() == -1

        with mock.patch.object(psutil, "cpu_count", side_effect=OSError):
            assert ProcessorTool.get_processor_core_count() == -1

    def test_get_processor_thread_count(self):
        with mock.patch.object(psutil, "cpu_count", return_value=16) as countMethod:
            assert ProcessorTool.get_processor_thread_count() == 16
            countMethod.assert_called_once_with(logical=True)

        with mock.patch.object(psutil, "cpu_count", return_value=None):
            assert ProcessorTool.get_processor_thread_count() == -1

        with mock.patch.object(psutil, "cpu_count", side_effect=OSError):
            assert ProcessorTool.get_processor_thread_count() == -1

    """frequency methods tests"""
    def test_get_processor_frequencies(self):
        with mock.patch.object(psutil, "cpu_freq", create=True, return_value=SimpleNamespace(max=4200, min=800, current=3600)):
            assert ProcessorTool.get_processor_max_frequency() == 4200.0
            assert ProcessorTool.get_processor_min_frequency() == 800.0
            assert ProcessorTool.get_processor_current_frequency() == 3600.0

        with mock.patch.object(psutil, "cpu_freq", create=True, return_value=SimpleNamespace(max=0, min=0, current=0)):
            assert ProcessorTool.get_processor_max_frequency() == -1.0
            assert ProcessorTool.get_processor_min_frequency() == -1.0
            assert ProcessorTool.get_processor_current_frequency() == -1.0

        with mock.patch.object(psutil, "cpu_freq", create=True, return_value=None):
            assert ProcessorTool.get_processor_max_frequency() == -1.0
            assert ProcessorTool.get_processor_min_frequency() == -1.0
            assert ProcessorTool.get_processor_current_frequency() == -1.0

    """usage methods tests"""
    def test_get_processor_usage_percentage(self):
        with mock.patch.object(psutil, "cpu_percent", return_value=12.5) as usageMethod:
            assert ProcessorTool.get_processor_usage_percentage() == 12.5
            usageMethod.assert_called_once_with(interval=PROCESSOR_MEASURE_DURATION)

        with mock.patch.object(psutil, "cpu_percent", side_effect=OSError):
            assert ProcessorTool.get_processor_usage_percentage() == -1.0

        for badDuration in [0, -1, "1", None]:
            assert ProcessorTool.get_processor_usage_percentage(badDuration) == -1.0

    def test_get_processor_usage_by_thread(self):
        with mock.patch.object(psutil, "cpu_percent", return_value=[10, 20.5]) as usageMethod:
            assert ProcessorTool.get_processor_usage_by_thread(0.2) == [10.0, 20.5]
            usageMethod.assert_called_once_with(interval=0.2, percpu=True)

        with mock.patch.object(psutil, "cpu_percent", side_effect=OSError):
            assert ProcessorTool.get_processor_usage_by_thread() == []

        for badDuration in [0, -1, "1", None]:
            assert ProcessorTool.get_processor_usage_by_thread(badDuration) == []

    def test_get_processor_temperature(self):
        # create=True: this method of psutil exists only on Linux
        for sensorName in PROCESSOR_SENSOR_NAMES:
            with mock.patch.object(psutil, "sensors_temperatures", create=True, return_value={"disk": [], sensorName: [SimpleNamespace(current=52)]}):
                assert ProcessorTool.get_processor_temperature() == 52.0

        with mock.patch.object(psutil, "sensors_temperatures", create=True, return_value={"coretemp": []}):
            assert ProcessorTool.get_processor_temperature() == -1.0

        with mock.patch.object(psutil, "sensors_temperatures", create=True, side_effect=OSError):
            assert ProcessorTool.get_processor_temperature() == -1.0

    """informations methods tests"""
    def test_get_processor_informations(self):
        informations = ProcessorTool.get_processor_informations()
        assert list(informations.keys()) == ["name", "maxFrequency", "minFrequency", "currentFrequency", "usagePercentage", "coreCount", "threadCount"]
        assert informations["name"] == ProcessorTool.get_processor_name()
        assert informations["threadCount"] == ProcessorTool.get_processor_thread_count()

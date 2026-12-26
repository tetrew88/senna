"""extra import"""
import json
import unittest
from types import SimpleNamespace
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import psutil

class Test_systemStockageTool_u(unittest.TestCase):
    """
        testing class of the SystemStockageTool

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                read_partitions
                get_stockage_paths
                get_stockage_name
                get_stockage_format
                get_stockage_memory
                have_enough_memory
                format_memory
                get_stockage_informations
    """

    def setUp(self):
        self.systemStockageTool = SystemStockageTool(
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
        assert isinstance(self.systemStockageTool, SystemStockageTool)
        assert isinstance(self.systemStockageTool, Tool)
        assert isinstance(self.systemStockageTool, MainClass)
        assert self.systemStockageTool.isConform == True

    def test_creation(self):
        defaultTool = SystemStockageTool()
        assert defaultTool.readOnly == True
        assert defaultTool.classType == "SystemStockageTool"
        assert defaultTool.className == "SystemStockageTool"
        assert defaultTool.toolType == "systemStockageTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            SystemStockageTool(toolId="bad_int")

    """init methods tests"""
    def test__init_from_dict__(self):
        createdTool = SystemStockageTool.__init_from_dict__(self.systemStockageTool.to_dict())
        assert isinstance(createdTool, SystemStockageTool)
        assert createdTool == self.systemStockageTool
        assert createdTool.toolConfig == {"option": {"level": 1}}

        with self.assertRaises(TypeError):
            SystemStockageTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageTool.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdTool = SystemStockageTool.__init_from_json__(self.systemStockageTool.to_json())
        assert isinstance(createdTool, SystemStockageTool)
        assert createdTool == self.systemStockageTool

        with self.assertRaises(TypeError):
            SystemStockageTool.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            SystemStockageTool.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdTool = SystemStockageTool.__init_from_bytes__(self.systemStockageTool.to_bytes())
        assert isinstance(createdTool, SystemStockageTool)
        assert createdTool == self.systemStockageTool

        with self.assertRaises(TypeError):
            SystemStockageTool.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            SystemStockageTool.__init_from_bytes__(b"\xff\xfe")

    def build_partitions(self):
        return [
            SimpleNamespace(device="disk one", mountpoint="first/disk", fstype="NTFS"),
            SimpleNamespace(device="disk two", mountpoint="second/disk", fstype="ext4"),
            SimpleNamespace(device="disk two again", mountpoint="second/disk", fstype="ext4")
        ]

    """search methods tests"""
    def test_read_partitions(self):
        partitions = self.build_partitions()

        with mock.patch.object(psutil, "disk_partitions", return_value=partitions):
            assert SystemStockageTool.read_partitions() == partitions

        with mock.patch.object(psutil, "disk_partitions", side_effect=OSError):
            assert SystemStockageTool.read_partitions() == []

    def test_get_stockage_paths(self):
        with mock.patch.object(psutil, "disk_partitions", return_value=self.build_partitions()):
            assert SystemStockageTool.get_stockage_paths() == ["first/disk", "second/disk"]

    def test_get_stockage_name(self):
        with mock.patch.object(psutil, "disk_partitions", return_value=self.build_partitions()):
            assert SystemStockageTool.get_stockage_name("second/disk") == "disk two"
            assert SystemStockageTool.get_stockage_name("unknown/disk") == ""

    def test_get_stockage_format(self):
        with mock.patch.object(psutil, "disk_partitions", return_value=self.build_partitions()):
            assert SystemStockageTool.get_stockage_format("first/disk") == "NTFS"
            assert SystemStockageTool.get_stockage_format("unknown/disk") == ""

    """memory methods tests"""
    def test_get_stockage_memory(self):
        with mock.patch.object(psutil, "disk_usage", return_value=SimpleNamespace(total=1000, used=250, free=750, percent=25)):
            assert SystemStockageTool.get_stockage_memory("first/disk") == {"total": 1000, "used": 250, "available": 750, "usagePercentage": 25.0}
            assert SystemStockageTool.get_stockage_total_memory("first/disk") == 1000
            assert SystemStockageTool.get_stockage_used_memory("first/disk") == 250
            assert SystemStockageTool.get_stockage_available_memory("first/disk") == 750
            assert SystemStockageTool.get_stockage_usage_percentage("first/disk") == 25.0

        unknownMemory = {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

        with mock.patch.object(psutil, "disk_usage", side_effect=OSError):
            assert SystemStockageTool.get_stockage_memory("first/disk") == unknownMemory

        for badPath in ["", None, 12, b"first/disk"]:
            assert SystemStockageTool.get_stockage_memory(badPath) == unknownMemory

    def test_have_enough_memory(self):
        with mock.patch.object(psutil, "disk_usage", return_value=SimpleNamespace(total=1000, used=250, free=750, percent=25)):
            assert SystemStockageTool.have_enough_memory("first/disk", 0) == True
            assert SystemStockageTool.have_enough_memory("first/disk", 750) == True
            assert SystemStockageTool.have_enough_memory("first/disk", 751) == False

            for badMemory in [-1, "750", None, 7.5]:
                assert SystemStockageTool.have_enough_memory("first/disk", badMemory) == False

        with mock.patch.object(psutil, "disk_usage", side_effect=OSError):
            assert SystemStockageTool.have_enough_memory("first/disk", 0) == False

    def test_format_memory(self):
        for memory, awaitedText in [
            (0, "0 B"),
            (1023, "1023 B"),
            (1024, "1.0 KB"),
            (1536, "1.5 KB"),
            (1024 ** 2 - 1, "1.0 MB"),
            (1024 ** 3, "1.0 GB"),
            (17_071_734_784, "15.9 GB"),
            (1024 ** 4, "1.0 TB"),
            (1024 ** 5, "1.0 PB"),
            (1024 ** 6, "1024.0 PB")
        ]:
            assert SystemStockageTool.format_memory(memory) == awaitedText

        for badMemory in [-1, "1024", None, 1.5]:
            assert SystemStockageTool.format_memory(badMemory) == ""

    """informations methods tests"""
    def test_get_stockage_informations(self):
        with mock.patch.object(psutil, "disk_partitions", return_value=self.build_partitions()):
            with mock.patch.object(psutil, "disk_usage", return_value=SimpleNamespace(total=1000, used=250, free=750, percent=25)):
                awaitedInformations = {
                    "path": "first/disk",
                    "name": "disk one",
                    "format": "NTFS",
                    "totalMemory": 1000,
                    "usedMemory": 250,
                    "availableMemory": 750,
                    "usagePercentage": 25.0
                }
                assert SystemStockageTool.get_stockage_informations("first/disk") == awaitedInformations

                stockagesInformations = SystemStockageTool.get_stockages_informations()
                assert len(stockagesInformations) == 2
                assert stockagesInformations[0] == awaitedInformations

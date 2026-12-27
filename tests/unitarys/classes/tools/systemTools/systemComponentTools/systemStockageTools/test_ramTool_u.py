"""extra import"""
import unittest
from types import SimpleNamespace
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import psutil
from tests.commons.commonClassTests_u import *

class Test_ramTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the RamTool

            heritage:
                CommonClassTests_u

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                get_ram_memory
                get_swap_memory
                get_ram_informations
    """

    coreClass = RamTool

    def setUp(self):
        self.ramTool = RamTool(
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
        self.instance = self.ramTool

    def test_class_conformity(self):
        assert isinstance(self.ramTool, RamTool)
        assert isinstance(self.ramTool, Tool)
        assert isinstance(self.ramTool, MainClass)
        assert self.ramTool.isConform == True

    def test_creation(self):
        defaultTool = RamTool()
        assert defaultTool.readOnly == True
        assert defaultTool.classType == "RamTool"
        assert defaultTool.className == "RamTool"
        assert defaultTool.toolType == "ramTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            RamTool(toolId="bad_int")

    """memory methods tests"""
    def test_get_ram_memory(self):
        with mock.patch.object(psutil, "virtual_memory", return_value=SimpleNamespace(total=1000, used=400, available=600, percent=40)):
            assert RamTool.get_ram_memory() == {"total": 1000, "used": 400, "available": 600, "usagePercentage": 40.0}
            assert RamTool.get_ram_total_memory() == 1000
            assert RamTool.get_ram_used_memory() == 400
            assert RamTool.get_ram_available_memory() == 600
            assert RamTool.get_ram_usage_percentage() == 40.0

        with mock.patch.object(psutil, "virtual_memory", side_effect=OSError):
            assert RamTool.get_ram_memory() == {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

    def test_get_swap_memory(self):
        with mock.patch.object(psutil, "swap_memory", return_value=SimpleNamespace(total=500, used=100, free=400, percent=20)):
            assert RamTool.get_swap_memory() == {"total": 500, "used": 100, "available": 400, "usagePercentage": 20.0}

        with mock.patch.object(psutil, "swap_memory", side_effect=OSError):
            assert RamTool.get_swap_memory() == {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

    """informations methods tests"""
    def test_get_ram_informations(self):
        with mock.patch.object(psutil, "virtual_memory", return_value=SimpleNamespace(total=1000, used=400, available=600, percent=40)):
            assert RamTool.get_ram_informations() == {"totalMemory": 1000, "usedMemory": 400, "availableMemory": 600, "usagePercentage": 40.0}

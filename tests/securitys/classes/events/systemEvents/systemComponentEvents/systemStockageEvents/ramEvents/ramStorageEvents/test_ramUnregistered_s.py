"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamUnregistered
    target = RamTarget()

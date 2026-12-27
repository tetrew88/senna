"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamRegistered
    target = RamTarget()

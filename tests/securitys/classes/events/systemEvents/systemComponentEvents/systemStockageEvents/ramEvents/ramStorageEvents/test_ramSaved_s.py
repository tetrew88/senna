"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamSaved
    target = RamTarget()

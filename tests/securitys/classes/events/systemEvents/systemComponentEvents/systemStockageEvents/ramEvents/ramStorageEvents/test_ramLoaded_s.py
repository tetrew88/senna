"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamLoaded
    target = RamTarget()

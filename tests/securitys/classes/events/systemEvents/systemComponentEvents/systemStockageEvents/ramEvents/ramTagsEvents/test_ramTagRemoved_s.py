"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamTagRemoved
    target = RamTarget()

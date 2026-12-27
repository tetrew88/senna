"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamTagAdded
    target = RamTarget()

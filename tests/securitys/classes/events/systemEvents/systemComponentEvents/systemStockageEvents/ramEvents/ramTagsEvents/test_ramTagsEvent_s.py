"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamTagsEvent
    target = RamTarget()

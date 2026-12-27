"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamTagsEvent
    target = RamTarget()

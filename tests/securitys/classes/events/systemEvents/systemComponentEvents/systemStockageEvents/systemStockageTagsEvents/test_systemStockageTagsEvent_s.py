"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageTagsEvent
    target = SystemStockageTarget()

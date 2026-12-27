"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageTagRemoved
    target = SystemStockageTarget()

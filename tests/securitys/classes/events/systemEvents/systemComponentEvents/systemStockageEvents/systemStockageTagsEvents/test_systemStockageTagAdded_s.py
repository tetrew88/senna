"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageTagAdded
    target = SystemStockageTarget()

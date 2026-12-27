"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageTagAdded
    target = SystemStockageTarget()

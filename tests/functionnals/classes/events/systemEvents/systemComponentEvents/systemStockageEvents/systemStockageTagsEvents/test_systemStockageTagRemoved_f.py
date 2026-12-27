"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageTagRemoved
    target = SystemStockageTarget()

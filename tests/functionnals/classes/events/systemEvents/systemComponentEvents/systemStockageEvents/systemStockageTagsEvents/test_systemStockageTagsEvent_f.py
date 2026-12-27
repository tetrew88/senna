"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageTagsEvent
    target = SystemStockageTarget()

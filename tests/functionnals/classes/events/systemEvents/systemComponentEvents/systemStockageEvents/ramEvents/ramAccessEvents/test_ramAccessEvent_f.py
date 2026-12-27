"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamAccessEvent
    target = RamTarget()

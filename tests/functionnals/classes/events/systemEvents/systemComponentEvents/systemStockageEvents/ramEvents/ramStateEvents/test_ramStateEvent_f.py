"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamStateEvent
    target = RamTarget()

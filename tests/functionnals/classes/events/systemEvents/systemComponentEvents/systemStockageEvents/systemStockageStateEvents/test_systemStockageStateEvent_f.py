"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageStateEvent
    target = SystemStockageTarget()

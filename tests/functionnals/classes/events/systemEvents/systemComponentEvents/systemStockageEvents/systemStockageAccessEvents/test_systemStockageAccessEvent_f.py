"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageAccessEvent
    target = SystemStockageTarget()

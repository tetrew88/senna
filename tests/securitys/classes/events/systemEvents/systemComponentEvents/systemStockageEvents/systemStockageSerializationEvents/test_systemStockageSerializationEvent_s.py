"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageSerializationEvent
    target = SystemStockageTarget()

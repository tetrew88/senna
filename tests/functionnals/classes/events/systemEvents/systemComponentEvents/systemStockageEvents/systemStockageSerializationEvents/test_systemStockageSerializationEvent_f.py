"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageSerializationEvent
    target = SystemStockageTarget()

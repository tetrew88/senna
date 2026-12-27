"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageDeserialized
    target = SystemStockageTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageSerialized
    target = SystemStockageTarget()

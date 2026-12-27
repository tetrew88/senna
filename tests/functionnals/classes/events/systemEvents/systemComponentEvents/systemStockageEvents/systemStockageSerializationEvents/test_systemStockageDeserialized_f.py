"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageDeserialized
    target = SystemStockageTarget()

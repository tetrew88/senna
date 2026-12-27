"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageSerialized
    target = SystemStockageTarget()

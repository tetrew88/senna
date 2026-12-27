"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageLocked
    target = SystemStockageTarget()

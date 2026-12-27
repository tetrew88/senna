"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockagePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockagePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockagePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockagePriorityChanged
    target = SystemStockageTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockagePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockagePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockagePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockagePriorityChanged
    target = SystemStockageTarget()

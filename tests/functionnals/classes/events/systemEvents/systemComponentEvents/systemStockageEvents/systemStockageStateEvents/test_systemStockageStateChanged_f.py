"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageStateChanged
    target = SystemStockageTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageConformityChecked
    target = SystemStockageTarget()

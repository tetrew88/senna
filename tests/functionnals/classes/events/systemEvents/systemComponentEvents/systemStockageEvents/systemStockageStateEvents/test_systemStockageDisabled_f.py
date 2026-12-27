"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageDisabled
    target = SystemStockageTarget()

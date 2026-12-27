"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageActivated
    target = SystemStockageTarget()

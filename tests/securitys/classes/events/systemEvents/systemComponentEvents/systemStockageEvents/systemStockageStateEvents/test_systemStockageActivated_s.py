"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageActivated
    target = SystemStockageTarget()

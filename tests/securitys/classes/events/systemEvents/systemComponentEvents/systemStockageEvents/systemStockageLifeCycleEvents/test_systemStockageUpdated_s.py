"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageUpdated
    target = SystemStockageTarget()

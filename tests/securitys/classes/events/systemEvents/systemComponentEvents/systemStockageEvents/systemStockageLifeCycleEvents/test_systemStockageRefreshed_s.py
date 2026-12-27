"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageRefreshed
    target = SystemStockageTarget()

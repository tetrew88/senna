"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageRefreshed
    target = SystemStockageTarget()

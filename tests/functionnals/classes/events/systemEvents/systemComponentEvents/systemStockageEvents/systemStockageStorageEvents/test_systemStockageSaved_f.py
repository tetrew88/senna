"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageSaved
    target = SystemStockageTarget()

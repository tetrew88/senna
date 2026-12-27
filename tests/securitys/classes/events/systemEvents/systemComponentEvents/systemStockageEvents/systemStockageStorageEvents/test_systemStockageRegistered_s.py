"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageRegistered
    target = SystemStockageTarget()

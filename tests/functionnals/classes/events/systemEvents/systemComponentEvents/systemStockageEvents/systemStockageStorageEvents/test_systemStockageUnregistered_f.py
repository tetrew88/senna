"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageUnregistered
    target = SystemStockageTarget()

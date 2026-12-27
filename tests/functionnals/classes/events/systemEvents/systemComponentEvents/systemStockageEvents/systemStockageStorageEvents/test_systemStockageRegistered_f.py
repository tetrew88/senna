"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageRegistered
    target = SystemStockageTarget()

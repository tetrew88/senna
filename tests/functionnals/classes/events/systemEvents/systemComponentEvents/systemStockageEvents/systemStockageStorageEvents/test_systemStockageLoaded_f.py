"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageLoaded
    target = SystemStockageTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamLoaded
    target = RamTarget()

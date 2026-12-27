"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamRegistered
    target = RamTarget()

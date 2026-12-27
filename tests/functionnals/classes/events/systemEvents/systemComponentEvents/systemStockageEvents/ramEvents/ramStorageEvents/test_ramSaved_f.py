"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamSaved
    target = RamTarget()

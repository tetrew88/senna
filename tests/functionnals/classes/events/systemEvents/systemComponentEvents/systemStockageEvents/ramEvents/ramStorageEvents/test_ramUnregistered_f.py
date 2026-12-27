"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamUnregistered
    target = RamTarget()

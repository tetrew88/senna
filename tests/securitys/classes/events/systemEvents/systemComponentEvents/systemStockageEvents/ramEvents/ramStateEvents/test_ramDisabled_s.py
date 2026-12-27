"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamDisabled
    target = RamTarget()

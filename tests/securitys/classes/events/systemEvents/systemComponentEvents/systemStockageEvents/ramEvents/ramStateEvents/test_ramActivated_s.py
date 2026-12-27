"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamActivated
    target = RamTarget()

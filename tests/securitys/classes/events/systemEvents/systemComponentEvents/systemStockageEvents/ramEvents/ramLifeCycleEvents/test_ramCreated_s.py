"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamCreated
    target = RamTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamUpdated
    target = RamTarget()

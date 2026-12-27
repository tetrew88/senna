"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamRefreshed
    target = RamTarget()

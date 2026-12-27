"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamTimeToLiveUpdated
    target = RamTarget()

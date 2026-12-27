"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamTimeToLiveResetted
    target = RamTarget()

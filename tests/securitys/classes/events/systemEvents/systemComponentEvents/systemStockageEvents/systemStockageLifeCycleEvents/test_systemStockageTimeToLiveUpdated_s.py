"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageTimeToLiveUpdated
    target = SystemStockageTarget()

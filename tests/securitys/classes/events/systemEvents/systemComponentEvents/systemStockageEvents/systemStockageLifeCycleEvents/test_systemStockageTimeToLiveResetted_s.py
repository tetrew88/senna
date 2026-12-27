"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageTimeToLiveResetted
    target = SystemStockageTarget()

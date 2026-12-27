"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageTimeToLiveUpdated
    target = SystemStockageTarget()

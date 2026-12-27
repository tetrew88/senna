"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageTimeToLiveResetted
    target = SystemStockageTarget()

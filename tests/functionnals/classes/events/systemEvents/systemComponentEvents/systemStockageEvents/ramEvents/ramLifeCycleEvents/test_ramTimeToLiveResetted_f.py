"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamTimeToLiveResetted
    target = RamTarget()

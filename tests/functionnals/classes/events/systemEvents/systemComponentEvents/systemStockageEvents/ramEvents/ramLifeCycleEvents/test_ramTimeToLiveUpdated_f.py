"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamTimeToLiveUpdated
    target = RamTarget()

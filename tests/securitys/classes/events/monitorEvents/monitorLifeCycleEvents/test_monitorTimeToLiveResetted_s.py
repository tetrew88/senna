"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorTimeToLiveResetted
    target = MonitorTarget()

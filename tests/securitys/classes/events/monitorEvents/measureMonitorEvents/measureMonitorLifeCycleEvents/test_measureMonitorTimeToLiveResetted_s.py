"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorTimeToLiveResetted
    target = MeasureMonitorTarget()
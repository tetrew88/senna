"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorTimeToLiveUpdated
    target = MeasureMonitorTarget()
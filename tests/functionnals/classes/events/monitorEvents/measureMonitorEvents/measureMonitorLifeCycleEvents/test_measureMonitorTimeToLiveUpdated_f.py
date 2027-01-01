"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorTimeToLiveUpdated
    target = MeasureMonitorTarget()
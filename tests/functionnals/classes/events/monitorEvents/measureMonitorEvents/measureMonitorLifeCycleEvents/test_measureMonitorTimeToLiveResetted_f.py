"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorTimeToLiveResetted
    target = MeasureMonitorTarget()
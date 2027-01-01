"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorExpired
    target = MeasureMonitorTarget()
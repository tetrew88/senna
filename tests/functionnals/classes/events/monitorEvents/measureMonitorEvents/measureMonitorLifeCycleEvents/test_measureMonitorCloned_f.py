"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorCloned
    target = MeasureMonitorTarget()
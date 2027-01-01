"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorStopped
    target = MeasureMonitorTarget()
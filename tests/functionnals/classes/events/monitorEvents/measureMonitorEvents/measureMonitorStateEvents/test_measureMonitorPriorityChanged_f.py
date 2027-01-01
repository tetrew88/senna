"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorPriorityChanged
    target = MeasureMonitorTarget()
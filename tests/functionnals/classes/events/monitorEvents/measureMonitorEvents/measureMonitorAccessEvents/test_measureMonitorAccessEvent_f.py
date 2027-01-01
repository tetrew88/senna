"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorAccessEvents.measureMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorAccessEvent
    target = MeasureMonitorTarget()
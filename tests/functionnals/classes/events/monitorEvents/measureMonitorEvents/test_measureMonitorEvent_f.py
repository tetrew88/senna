"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorEvent
    target = MeasureMonitorTarget()
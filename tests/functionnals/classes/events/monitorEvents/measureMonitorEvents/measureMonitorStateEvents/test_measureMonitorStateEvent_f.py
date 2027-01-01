"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorStateEvent
    target = MeasureMonitorTarget()
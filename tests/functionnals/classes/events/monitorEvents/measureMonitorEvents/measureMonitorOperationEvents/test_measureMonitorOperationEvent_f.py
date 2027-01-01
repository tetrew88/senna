"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorOperationEvent
    target = MeasureMonitorTarget()
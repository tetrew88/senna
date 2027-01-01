"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorSerializationEvent
    target = MeasureMonitorTarget()
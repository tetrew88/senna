"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorSerialized
    target = MeasureMonitorTarget()
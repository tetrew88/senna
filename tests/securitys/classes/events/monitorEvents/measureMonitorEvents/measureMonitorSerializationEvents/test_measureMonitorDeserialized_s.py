"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorDeserialized
    target = MeasureMonitorTarget()
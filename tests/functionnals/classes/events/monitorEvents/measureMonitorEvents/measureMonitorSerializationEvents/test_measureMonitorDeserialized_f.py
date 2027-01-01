"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorDeserialized
    target = MeasureMonitorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorSerialized
    target = MeasureMonitorTarget()
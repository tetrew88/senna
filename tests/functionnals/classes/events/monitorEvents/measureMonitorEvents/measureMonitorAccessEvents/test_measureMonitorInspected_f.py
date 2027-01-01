"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorAccessEvents.measureMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorInspected
    target = MeasureMonitorTarget()
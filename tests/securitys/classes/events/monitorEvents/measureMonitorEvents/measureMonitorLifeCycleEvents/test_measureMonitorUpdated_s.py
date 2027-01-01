"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorUpdated
    target = MeasureMonitorTarget()
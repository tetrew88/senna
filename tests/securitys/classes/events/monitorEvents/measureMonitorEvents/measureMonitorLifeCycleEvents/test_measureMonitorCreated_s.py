"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorCreated
    target = MeasureMonitorTarget()
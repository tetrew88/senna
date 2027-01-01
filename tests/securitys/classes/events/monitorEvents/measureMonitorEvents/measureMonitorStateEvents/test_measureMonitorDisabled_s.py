"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorDisabled
    target = MeasureMonitorTarget()
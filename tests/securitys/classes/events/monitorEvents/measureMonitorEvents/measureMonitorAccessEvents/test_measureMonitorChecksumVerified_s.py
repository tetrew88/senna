"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorAccessEvents.measureMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorChecksumVerified
    target = MeasureMonitorTarget()
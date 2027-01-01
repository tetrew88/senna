"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorAccessEvents.measureMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorChecksumVerified
    target = MeasureMonitorTarget()
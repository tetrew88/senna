"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.measureMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorAccessDenied
    target = MeasureMonitorTarget()
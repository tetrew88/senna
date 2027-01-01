"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.measureMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorAccessDenied
    target = MeasureMonitorTarget()
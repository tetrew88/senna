"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorReadOnlyError
    target = MeasureMonitorTarget()
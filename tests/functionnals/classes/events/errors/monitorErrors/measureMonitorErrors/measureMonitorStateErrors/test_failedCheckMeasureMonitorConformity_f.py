"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedCheckMeasureMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasureMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasureMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasureMonitorConformity
    target = MeasureMonitorTarget()
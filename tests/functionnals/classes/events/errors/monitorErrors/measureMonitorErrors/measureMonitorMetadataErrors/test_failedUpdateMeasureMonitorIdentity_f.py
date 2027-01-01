"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.failedUpdateMeasureMonitorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureMonitorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureMonitorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureMonitorIdentity
    target = MeasureMonitorTarget()
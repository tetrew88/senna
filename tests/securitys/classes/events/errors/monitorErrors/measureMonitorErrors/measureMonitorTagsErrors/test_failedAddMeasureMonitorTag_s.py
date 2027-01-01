"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedAddMeasureMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddMeasureMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddMeasureMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddMeasureMonitorTag
    target = MeasureMonitorTarget()
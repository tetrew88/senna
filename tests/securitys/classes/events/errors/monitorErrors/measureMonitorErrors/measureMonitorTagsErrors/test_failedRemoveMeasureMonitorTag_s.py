"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedRemoveMeasureMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveMeasureMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveMeasureMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveMeasureMonitorTag
    target = MeasureMonitorTarget()
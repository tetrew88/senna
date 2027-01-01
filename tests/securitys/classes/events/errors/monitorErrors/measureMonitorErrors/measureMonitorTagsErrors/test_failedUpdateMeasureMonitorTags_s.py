"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedUpdateMeasureMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureMonitorTags
    target = MeasureMonitorTarget()
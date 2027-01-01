"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedUpdateMeasureMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureMonitorTags
    target = MeasureMonitorTarget()
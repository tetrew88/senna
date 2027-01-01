"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedRemoveMeasureMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveMeasureMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveMeasureMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveMeasureMonitorTag
    target = MeasureMonitorTarget()
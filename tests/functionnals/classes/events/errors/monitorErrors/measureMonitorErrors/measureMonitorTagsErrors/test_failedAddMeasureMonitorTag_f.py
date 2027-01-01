"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedAddMeasureMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddMeasureMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddMeasureMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddMeasureMonitorTag
    target = MeasureMonitorTarget()
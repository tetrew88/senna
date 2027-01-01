"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedChangeMeasureMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeMeasureMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeMeasureMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeMeasureMonitorState
    target = MeasureMonitorTarget()
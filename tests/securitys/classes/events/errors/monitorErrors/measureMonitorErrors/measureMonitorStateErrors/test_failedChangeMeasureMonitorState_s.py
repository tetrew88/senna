"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedChangeMeasureMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeMeasureMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeMeasureMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeMeasureMonitorState
    target = MeasureMonitorTarget()
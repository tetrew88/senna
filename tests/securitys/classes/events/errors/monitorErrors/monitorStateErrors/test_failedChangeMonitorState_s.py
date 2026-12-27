"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedChangeMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeMonitorState
    target = MonitorTarget()

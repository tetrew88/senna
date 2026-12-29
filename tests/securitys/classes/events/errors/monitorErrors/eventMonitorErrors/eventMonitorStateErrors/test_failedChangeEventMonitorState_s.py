"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedChangeEventMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeEventMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeEventMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeEventMonitorState
    target = EventMonitorTarget()

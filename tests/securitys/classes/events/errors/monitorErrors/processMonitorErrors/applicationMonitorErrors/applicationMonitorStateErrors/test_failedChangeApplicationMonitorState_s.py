"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedChangeApplicationMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeApplicationMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeApplicationMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeApplicationMonitorState
    target = ApplicationMonitorTarget()

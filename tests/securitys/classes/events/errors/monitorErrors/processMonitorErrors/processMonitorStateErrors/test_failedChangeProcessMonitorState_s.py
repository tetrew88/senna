"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedChangeProcessMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProcessMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProcessMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProcessMonitorState
    target = ProcessMonitorTarget()

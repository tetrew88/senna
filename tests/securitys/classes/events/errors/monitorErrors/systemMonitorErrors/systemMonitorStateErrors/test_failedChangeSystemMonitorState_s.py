"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedChangeSystemMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSystemMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSystemMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSystemMonitorState
    target = SystemMonitorTarget()

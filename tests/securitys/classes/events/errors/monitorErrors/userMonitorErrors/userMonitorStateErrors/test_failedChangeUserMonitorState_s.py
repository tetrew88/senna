"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedChangeUserMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserMonitorState
    target = UserMonitorTarget()

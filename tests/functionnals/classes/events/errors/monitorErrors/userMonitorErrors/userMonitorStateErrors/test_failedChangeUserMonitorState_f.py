"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedChangeUserMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserMonitorState
    target = UserMonitorTarget()

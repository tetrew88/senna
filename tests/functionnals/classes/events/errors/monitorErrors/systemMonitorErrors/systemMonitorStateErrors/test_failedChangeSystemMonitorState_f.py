"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedChangeSystemMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSystemMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSystemMonitorState
    target = SystemMonitorTarget()

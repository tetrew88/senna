"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedChangeMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeMonitorState
    target = MonitorTarget()

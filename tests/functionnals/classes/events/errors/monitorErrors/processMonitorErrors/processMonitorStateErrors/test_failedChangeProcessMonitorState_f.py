"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedChangeProcessMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProcessMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProcessMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProcessMonitorState
    target = ProcessMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedChangeApplicationMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeApplicationMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeApplicationMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeApplicationMonitorState
    target = ApplicationMonitorTarget()

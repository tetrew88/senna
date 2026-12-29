"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedChangeEventMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEventMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEventMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEventMonitorState
    target = EventMonitorTarget()

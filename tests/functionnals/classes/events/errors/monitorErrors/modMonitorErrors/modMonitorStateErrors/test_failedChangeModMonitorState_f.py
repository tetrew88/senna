"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedChangeModMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeModMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeModMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeModMonitorState
    target = ModMonitorTarget()

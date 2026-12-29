"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedChangeModMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeModMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeModMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeModMonitorState
    target = ModMonitorTarget()

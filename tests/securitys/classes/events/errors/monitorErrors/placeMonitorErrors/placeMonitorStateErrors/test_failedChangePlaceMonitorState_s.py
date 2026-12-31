"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedChangePlaceMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePlaceMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePlaceMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePlaceMonitorState
    target = PlaceMonitorTarget()
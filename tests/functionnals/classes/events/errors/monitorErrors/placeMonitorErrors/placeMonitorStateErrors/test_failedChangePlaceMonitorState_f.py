"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedChangePlaceMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePlaceMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePlaceMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePlaceMonitorState
    target = PlaceMonitorTarget()
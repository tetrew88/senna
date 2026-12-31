"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedChangePlaceMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePlaceMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePlaceMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePlaceMonitorPriority
    target = PlaceMonitorTarget()
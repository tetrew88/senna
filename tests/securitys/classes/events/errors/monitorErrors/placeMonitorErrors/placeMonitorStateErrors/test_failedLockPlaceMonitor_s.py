"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedLockPlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockPlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockPlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockPlaceMonitor
    target = PlaceMonitorTarget()
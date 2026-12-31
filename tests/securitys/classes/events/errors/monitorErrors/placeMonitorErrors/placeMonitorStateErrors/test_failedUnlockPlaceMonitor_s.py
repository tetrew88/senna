"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedUnlockPlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockPlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockPlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockPlaceMonitor
    target = PlaceMonitorTarget()
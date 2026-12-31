"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedUnregisterPlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterPlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterPlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterPlaceMonitor
    target = PlaceMonitorTarget()
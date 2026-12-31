"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedRegisterPlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterPlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterPlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterPlaceMonitor
    target = PlaceMonitorTarget()
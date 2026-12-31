"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedUnregisterPlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterPlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterPlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterPlaceMonitor
    target = PlaceMonitorTarget()
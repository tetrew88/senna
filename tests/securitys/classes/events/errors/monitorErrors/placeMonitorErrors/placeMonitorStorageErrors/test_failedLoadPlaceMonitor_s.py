"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedLoadPlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadPlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadPlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadPlaceMonitor
    target = PlaceMonitorTarget()
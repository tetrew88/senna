"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedSavePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSavePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSavePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSavePlaceMonitor
    target = PlaceMonitorTarget()
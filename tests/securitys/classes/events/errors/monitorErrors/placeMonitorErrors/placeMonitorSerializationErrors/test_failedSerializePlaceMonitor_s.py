"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.failedSerializePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializePlaceMonitor
    target = PlaceMonitorTarget()
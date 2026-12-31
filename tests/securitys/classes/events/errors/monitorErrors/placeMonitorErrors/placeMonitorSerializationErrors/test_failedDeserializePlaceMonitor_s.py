"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.failedDeserializePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializePlaceMonitor
    target = PlaceMonitorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.failedDeserializePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializePlaceMonitor
    target = PlaceMonitorTarget()
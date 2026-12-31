"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.failedSerializePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializePlaceMonitor
    target = PlaceMonitorTarget()
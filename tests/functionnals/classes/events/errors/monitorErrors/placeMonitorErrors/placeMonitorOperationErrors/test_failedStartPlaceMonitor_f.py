"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedStartPlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartPlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartPlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartPlaceMonitor
    target = PlaceMonitorTarget()
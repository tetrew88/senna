"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedDisablePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisablePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisablePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisablePlaceMonitor
    target = PlaceMonitorTarget()
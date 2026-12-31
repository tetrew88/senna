"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedLockPlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockPlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockPlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockPlaceMonitor
    target = PlaceMonitorTarget()
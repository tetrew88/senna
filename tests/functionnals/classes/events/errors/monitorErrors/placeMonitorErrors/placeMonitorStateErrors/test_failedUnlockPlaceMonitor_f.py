"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedUnlockPlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockPlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockPlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockPlaceMonitor
    target = PlaceMonitorTarget()
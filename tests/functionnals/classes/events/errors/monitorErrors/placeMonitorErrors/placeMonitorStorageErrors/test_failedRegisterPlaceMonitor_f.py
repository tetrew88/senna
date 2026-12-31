"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedRegisterPlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterPlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterPlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterPlaceMonitor
    target = PlaceMonitorTarget()
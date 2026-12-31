"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedSavePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSavePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSavePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSavePlaceMonitor
    target = PlaceMonitorTarget()
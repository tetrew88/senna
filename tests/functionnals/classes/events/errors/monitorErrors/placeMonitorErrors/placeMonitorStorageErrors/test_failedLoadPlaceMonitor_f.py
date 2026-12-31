"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedLoadPlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadPlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadPlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadPlaceMonitor
    target = PlaceMonitorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedResetPlaceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetPlaceMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetPlaceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetPlaceMonitorTimeToLive
    target = PlaceMonitorTarget()
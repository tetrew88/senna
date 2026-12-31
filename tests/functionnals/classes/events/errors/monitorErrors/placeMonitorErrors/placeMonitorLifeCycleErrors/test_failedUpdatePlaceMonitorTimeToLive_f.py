"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedUpdatePlaceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceMonitorTimeToLive
    target = PlaceMonitorTarget()
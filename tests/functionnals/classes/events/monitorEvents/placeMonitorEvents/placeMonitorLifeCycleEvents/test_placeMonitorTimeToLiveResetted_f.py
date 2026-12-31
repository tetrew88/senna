"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorTimeToLiveResetted
    target = PlaceMonitorTarget()
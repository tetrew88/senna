"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorStarted
    target = PlaceMonitorTarget()
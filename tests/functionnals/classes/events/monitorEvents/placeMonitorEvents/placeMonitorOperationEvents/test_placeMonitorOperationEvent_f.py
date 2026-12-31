"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorOperationEvent
    target = PlaceMonitorTarget()
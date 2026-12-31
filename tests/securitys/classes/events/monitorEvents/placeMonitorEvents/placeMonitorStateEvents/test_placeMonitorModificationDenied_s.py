"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorModificationDenied
    target = PlaceMonitorTarget()
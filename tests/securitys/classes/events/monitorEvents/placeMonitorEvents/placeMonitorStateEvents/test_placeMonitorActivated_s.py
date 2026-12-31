"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorActivated
    target = PlaceMonitorTarget()
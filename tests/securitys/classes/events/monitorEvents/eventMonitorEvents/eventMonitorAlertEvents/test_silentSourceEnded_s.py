"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceEnded import *
from tests.commons.commonTargetEventTests_s import *

class Test_silentSourceEnded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SilentSourceEnded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SilentSourceEnded
    target = EventMonitorTarget()

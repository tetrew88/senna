"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceDetected import *
from tests.commons.commonTargetEventTests_s import *

class Test_silentSourceDetected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SilentSourceDetected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SilentSourceDetected
    target = EventMonitorTarget()

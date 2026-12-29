"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceDetected import *
from tests.commons.commonTargetEventTests_f import *

class Test_silentSourceDetected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SilentSourceDetected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SilentSourceDetected
    target = EventMonitorTarget()

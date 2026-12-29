"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceEnded import *
from tests.commons.commonTargetEventTests_f import *

class Test_silentSourceEnded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SilentSourceEnded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SilentSourceEnded
    target = EventMonitorTarget()

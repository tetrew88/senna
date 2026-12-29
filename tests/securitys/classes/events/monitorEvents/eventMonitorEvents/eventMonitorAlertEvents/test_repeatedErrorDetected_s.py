"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorDetected import *
from tests.commons.commonTargetEventTests_s import *

class Test_repeatedErrorDetected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RepeatedErrorDetected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RepeatedErrorDetected
    target = EventMonitorTarget()

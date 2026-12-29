"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorDetected import *
from tests.commons.commonTargetEventTests_s import *

class Test_untreatedErrorDetected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UntreatedErrorDetected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UntreatedErrorDetected
    target = EventMonitorTarget()

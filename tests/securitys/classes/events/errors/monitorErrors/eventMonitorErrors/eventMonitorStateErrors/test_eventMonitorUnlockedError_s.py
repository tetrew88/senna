"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorUnlockedError
    target = EventMonitorTarget()

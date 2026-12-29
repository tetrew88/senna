"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorLockedError
    target = EventMonitorTarget()

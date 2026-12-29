"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorReadOnlyError
    target = EventMonitorTarget()

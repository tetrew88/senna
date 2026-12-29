"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorActiveError
    target = EventMonitorTarget()

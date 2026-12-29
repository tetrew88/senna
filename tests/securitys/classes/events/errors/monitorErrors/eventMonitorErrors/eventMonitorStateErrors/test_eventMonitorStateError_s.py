"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorStateError
    target = EventMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorPriorityError
    target = EventMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorInactiveError
    target = EventMonitorTarget()

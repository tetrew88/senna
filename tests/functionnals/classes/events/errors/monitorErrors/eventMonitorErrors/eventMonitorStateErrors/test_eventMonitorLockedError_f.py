"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorLockedError
    target = EventMonitorTarget()

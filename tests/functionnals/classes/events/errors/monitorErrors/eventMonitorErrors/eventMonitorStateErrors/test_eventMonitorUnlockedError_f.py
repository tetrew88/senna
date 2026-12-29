"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorUnlockedError
    target = EventMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorActiveError
    target = EventMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorStateError
    target = EventMonitorTarget()

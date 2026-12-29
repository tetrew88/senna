"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorPriorityError
    target = EventMonitorTarget()

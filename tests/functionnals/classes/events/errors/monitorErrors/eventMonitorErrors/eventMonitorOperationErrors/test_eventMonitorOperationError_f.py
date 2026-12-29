"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.eventMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorOperationError
    target = EventMonitorTarget()

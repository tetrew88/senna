"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorReadOnlyError
    target = EventMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.eventMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorAccessError
    target = EventMonitorTarget()

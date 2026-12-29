"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.eventMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorExpiredError
    target = EventMonitorTarget()

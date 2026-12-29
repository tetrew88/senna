"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.eventMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorExpiredError
    target = EventMonitorTarget()

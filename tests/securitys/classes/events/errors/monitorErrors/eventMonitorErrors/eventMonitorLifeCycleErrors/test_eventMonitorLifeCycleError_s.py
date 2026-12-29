"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.eventMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorLifeCycleError
    target = EventMonitorTarget()

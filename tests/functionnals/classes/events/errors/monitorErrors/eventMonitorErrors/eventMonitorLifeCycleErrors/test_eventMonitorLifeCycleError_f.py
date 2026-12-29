"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.eventMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorLifeCycleError
    target = EventMonitorTarget()

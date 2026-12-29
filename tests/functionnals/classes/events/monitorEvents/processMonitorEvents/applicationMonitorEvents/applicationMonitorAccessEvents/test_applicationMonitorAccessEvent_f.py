"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorAccessEvent
    target = ApplicationMonitorTarget()

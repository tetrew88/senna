"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorOperationEvent
    target = ApplicationMonitorTarget()

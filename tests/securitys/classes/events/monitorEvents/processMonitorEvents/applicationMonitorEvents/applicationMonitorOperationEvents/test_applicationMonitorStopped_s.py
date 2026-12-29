"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorStopped
    target = ApplicationMonitorTarget()

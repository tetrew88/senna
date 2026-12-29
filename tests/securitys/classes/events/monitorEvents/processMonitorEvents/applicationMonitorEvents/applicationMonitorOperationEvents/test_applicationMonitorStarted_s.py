"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorStarted
    target = ApplicationMonitorTarget()

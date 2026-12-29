"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorPriorityChanged
    target = ApplicationMonitorTarget()

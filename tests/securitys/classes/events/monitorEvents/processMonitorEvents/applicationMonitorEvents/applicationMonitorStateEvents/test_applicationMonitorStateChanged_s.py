"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorStateChanged
    target = ApplicationMonitorTarget()

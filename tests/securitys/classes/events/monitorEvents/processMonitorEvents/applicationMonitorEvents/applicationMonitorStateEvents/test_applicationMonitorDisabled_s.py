"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorDisabled
    target = ApplicationMonitorTarget()

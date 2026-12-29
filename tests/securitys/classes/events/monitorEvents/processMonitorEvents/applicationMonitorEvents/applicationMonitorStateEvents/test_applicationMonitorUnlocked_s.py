"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorUnlocked
    target = ApplicationMonitorTarget()

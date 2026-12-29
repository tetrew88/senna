"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorLocked
    target = ApplicationMonitorTarget()

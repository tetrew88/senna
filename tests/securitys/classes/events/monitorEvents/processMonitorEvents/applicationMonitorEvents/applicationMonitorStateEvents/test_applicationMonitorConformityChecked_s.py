"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorConformityChecked
    target = ApplicationMonitorTarget()

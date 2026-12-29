"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorConformityChecked
    target = ApplicationMonitorTarget()

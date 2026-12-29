"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorUpdated
    target = ApplicationMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorCreated
    target = ApplicationMonitorTarget()

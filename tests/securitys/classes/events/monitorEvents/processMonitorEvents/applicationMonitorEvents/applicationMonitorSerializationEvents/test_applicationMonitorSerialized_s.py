"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorSerialized
    target = ApplicationMonitorTarget()

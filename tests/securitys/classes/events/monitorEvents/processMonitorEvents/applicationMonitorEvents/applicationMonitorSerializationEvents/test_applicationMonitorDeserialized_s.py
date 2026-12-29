"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorDeserialized
    target = ApplicationMonitorTarget()

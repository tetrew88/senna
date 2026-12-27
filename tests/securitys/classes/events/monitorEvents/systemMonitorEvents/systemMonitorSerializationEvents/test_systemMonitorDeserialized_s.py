"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorDeserialized
    target = SystemMonitorTarget()

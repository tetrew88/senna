"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorSerialized
    target = SystemMonitorTarget()

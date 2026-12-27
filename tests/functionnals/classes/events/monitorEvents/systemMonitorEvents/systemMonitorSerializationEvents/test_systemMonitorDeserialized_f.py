"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorDeserialized
    target = SystemMonitorTarget()

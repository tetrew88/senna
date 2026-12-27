"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorSerialized
    target = SystemMonitorTarget()

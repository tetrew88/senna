"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorSerializationEvent
    target = SystemMonitorTarget()

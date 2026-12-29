"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorSerializationEvent
    target = ModMonitorTarget()

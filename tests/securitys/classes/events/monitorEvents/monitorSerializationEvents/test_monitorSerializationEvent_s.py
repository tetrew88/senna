"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorSerializationEvent
    target = MonitorTarget()

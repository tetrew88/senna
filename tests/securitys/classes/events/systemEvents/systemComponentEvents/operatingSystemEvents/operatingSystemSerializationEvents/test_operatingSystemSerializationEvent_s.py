"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemSerializationEvent
    target = OperatingSystemTarget()

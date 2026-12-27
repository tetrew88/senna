"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemSerializationEvent
    target = OperatingSystemTarget()

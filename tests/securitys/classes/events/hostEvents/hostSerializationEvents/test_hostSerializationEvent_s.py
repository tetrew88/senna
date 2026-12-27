"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostSerializationEvent
    target = HostTarget()

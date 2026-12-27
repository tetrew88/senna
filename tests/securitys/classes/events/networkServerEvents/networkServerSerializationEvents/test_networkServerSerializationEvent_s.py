"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerSerializationEvent
    target = NetworkServerTarget()

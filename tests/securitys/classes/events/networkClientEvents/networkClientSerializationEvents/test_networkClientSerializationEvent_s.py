"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientSerializationEvent
    target = NetworkClientTarget()

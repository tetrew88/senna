"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientSerializationEvent
    target = ServerClientTarget()

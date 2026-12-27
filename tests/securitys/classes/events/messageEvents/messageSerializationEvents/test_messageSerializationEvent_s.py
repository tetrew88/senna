"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageSerializationEvent
    target = MessageTarget()

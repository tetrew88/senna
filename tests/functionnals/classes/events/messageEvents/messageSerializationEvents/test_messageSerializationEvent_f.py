"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageSerializationEvent
    target = MessageTarget()

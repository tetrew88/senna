"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageSerialized
    target = MessageTarget()

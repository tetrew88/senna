"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageDeserialized
    target = MessageTarget()

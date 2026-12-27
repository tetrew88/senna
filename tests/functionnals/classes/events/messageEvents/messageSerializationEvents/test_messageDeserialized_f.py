"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageDeserialized
    target = MessageTarget()

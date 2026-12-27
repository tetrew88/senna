"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageSerialized
    target = MessageTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageReceived import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageReceived_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageReceived

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageReceived
    target = MessageTarget()

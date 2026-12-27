"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageReceived import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageReceived_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageReceived

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageReceived
    target = MessageTarget()

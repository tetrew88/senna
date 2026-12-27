"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageOperationEvent
    target = MessageTarget()

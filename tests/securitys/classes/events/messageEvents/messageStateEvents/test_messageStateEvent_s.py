"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageStateEvent
    target = MessageTarget()

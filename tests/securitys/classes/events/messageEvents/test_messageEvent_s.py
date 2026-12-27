"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageEvent
    target = MessageTarget()

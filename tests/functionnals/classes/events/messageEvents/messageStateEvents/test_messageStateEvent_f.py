"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageStateEvent
    target = MessageTarget()

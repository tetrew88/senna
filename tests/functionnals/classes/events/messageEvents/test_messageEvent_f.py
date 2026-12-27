"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageEvent
    target = MessageTarget()

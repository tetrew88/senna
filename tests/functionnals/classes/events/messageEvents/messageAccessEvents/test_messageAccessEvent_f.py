"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageAccessEvents.messageAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageAccessEvent
    target = MessageTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageOperationEvent
    target = MessageTarget()

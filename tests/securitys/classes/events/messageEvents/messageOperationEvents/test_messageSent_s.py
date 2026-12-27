"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageSent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageSent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageSent
    target = MessageTarget()

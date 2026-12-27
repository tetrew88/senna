"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSigned import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageSigned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageSigned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageSigned
    target = MessageTarget()

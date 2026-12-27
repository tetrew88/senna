"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSignatureVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageSignatureVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageSignatureVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageSignatureVerified
    target = MessageTarget()

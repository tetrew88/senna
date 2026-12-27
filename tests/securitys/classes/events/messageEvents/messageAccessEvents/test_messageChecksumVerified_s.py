"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageAccessEvents.messageChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageChecksumVerified
    target = MessageTarget()

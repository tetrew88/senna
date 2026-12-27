"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSignatureVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageSignatureVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageSignatureVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageSignatureVerified
    target = MessageTarget()

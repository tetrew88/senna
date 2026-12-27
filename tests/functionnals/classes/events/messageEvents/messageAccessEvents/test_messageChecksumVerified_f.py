"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageAccessEvents.messageChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageChecksumVerified
    target = MessageTarget()

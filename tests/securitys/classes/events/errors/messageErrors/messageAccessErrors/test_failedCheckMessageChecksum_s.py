"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.failedCheckMessageChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMessageChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMessageChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMessageChecksum
    target = MessageTarget()

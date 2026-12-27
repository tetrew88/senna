"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.failedCheckMessageChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMessageChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMessageChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMessageChecksum
    target = MessageTarget()

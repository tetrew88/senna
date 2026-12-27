"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.failedCheckSennaHostChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSennaHostChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSennaHostChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSennaHostChecksum
    target = SennaHostTarget()

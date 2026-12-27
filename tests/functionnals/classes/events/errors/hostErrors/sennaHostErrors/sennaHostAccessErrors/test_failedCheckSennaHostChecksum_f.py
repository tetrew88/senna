"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.failedCheckSennaHostChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSennaHostChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSennaHostChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSennaHostChecksum
    target = SennaHostTarget()

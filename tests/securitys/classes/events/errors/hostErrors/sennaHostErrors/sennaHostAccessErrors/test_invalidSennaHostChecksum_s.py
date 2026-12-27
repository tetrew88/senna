"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.invalidSennaHostChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSennaHostChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSennaHostChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSennaHostChecksum
    target = SennaHostTarget()

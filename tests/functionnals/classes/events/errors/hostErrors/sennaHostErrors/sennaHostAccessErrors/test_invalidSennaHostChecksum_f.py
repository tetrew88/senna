"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.invalidSennaHostChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSennaHostChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSennaHostChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidSennaHostChecksum
    target = SennaHostTarget()

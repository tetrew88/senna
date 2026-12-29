"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.invalidUserChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidUserChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidUserChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidUserChecksum
    target = UserTarget()

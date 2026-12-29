"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.invalidUserChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidUserChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidUserChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidUserChecksum
    target = UserTarget()

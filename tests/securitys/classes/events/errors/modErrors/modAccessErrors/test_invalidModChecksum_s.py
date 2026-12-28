"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.invalidModChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidModChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidModChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidModChecksum
    target = ModTarget()

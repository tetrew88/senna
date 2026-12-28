"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.invalidModChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidModChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidModChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidModChecksum
    target = ModTarget()

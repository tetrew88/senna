"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.invalidPersonAccessChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidPersonAccessChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidPersonAccessChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidPersonAccessChecksum
    target = PersonAccessTarget()

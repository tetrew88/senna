"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.invalidPersonChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidPersonChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidPersonChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidPersonChecksum
    target = PersonTarget()

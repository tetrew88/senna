"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.invalidPersonAccessChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidPersonAccessChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidPersonAccessChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidPersonAccessChecksum
    target = PersonAccessTarget()

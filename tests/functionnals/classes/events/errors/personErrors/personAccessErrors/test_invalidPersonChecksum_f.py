"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.invalidPersonChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidPersonChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidPersonChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidPersonChecksum
    target = PersonTarget()

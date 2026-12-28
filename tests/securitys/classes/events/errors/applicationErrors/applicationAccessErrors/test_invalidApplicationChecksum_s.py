"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.invalidApplicationChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidApplicationChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidApplicationChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidApplicationChecksum
    target = ApplicationTarget()

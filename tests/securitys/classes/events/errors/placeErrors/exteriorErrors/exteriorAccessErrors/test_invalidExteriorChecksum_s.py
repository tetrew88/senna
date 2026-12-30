"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.invalidExteriorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidExteriorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidExteriorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidExteriorChecksum
    target = ExteriorTarget()
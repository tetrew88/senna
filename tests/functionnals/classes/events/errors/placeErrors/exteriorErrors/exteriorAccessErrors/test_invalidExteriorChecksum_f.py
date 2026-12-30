"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.invalidExteriorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidExteriorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidExteriorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidExteriorChecksum
    target = ExteriorTarget()
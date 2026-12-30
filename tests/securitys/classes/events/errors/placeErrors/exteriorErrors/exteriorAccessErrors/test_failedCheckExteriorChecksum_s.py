"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.failedCheckExteriorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExteriorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExteriorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExteriorChecksum
    target = ExteriorTarget()
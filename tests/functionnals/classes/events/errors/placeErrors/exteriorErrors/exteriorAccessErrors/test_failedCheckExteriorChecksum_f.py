"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.failedCheckExteriorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExteriorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExteriorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExteriorChecksum
    target = ExteriorTarget()
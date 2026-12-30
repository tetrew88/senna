"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedCheckExteriorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExteriorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExteriorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExteriorConformity
    target = ExteriorTarget()
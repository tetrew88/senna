"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedCheckExteriorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExteriorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExteriorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExteriorConformity
    target = ExteriorTarget()
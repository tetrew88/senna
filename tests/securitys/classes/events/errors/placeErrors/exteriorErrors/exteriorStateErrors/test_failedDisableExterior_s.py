"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedDisableExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableExterior
    target = ExteriorTarget()
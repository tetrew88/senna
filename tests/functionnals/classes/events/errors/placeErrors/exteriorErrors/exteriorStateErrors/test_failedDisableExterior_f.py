"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedDisableExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableExterior
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedActivateExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateExterior
    target = ExteriorTarget()
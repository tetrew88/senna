"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedActivateExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateExterior
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.failedInspectExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectExterior
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorDimensions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExteriorDimensions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExteriorDimensions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExteriorDimensions
    target = ExteriorTarget()
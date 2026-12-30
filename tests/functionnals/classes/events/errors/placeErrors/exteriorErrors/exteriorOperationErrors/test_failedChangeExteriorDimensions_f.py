"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorDimensions import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeExteriorDimensions_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeExteriorDimensions

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeExteriorDimensions
    target = ExteriorTarget()
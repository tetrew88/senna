"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorType import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExteriorType_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExteriorType

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExteriorType
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorType import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeExteriorType_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeExteriorType

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeExteriorType
    target = ExteriorTarget()
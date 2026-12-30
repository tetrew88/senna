"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedChangeExteriorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExteriorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExteriorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExteriorState
    target = ExteriorTarget()
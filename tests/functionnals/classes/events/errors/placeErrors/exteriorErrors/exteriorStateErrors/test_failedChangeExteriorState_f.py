"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedChangeExteriorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeExteriorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeExteriorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeExteriorState
    target = ExteriorTarget()
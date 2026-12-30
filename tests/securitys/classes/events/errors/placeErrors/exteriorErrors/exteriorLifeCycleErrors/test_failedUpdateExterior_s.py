"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedUpdateExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExterior
    target = ExteriorTarget()
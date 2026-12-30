"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedCloneExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneExterior
    target = ExteriorTarget()
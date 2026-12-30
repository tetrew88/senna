"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedInitializeExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeExterior
    target = ExteriorTarget()
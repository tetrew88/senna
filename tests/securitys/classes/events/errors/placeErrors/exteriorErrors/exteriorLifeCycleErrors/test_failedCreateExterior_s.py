"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedCreateExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateExterior
    target = ExteriorTarget()
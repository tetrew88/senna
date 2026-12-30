"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedCloneExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneExterior
    target = ExteriorTarget()
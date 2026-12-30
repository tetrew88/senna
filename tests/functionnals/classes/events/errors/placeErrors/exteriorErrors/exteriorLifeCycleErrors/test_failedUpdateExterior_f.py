"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedUpdateExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExterior
    target = ExteriorTarget()
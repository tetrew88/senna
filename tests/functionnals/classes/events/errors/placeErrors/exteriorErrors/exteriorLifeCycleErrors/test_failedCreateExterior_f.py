"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedCreateExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateExterior
    target = ExteriorTarget()
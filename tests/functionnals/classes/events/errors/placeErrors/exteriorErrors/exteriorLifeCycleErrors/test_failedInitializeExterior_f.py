"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedInitializeExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeExterior
    target = ExteriorTarget()
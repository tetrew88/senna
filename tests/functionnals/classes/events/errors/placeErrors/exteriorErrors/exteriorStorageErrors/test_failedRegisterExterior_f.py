"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedRegisterExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterExterior
    target = ExteriorTarget()
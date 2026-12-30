"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedRegisterExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterExterior
    target = ExteriorTarget()
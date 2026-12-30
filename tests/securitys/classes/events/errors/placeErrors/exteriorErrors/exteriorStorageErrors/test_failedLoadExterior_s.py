"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedLoadExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadExterior
    target = ExteriorTarget()
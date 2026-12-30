"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedLoadExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadExterior
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedSaveExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveExterior
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedSaveExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveExterior
    target = ExteriorTarget()
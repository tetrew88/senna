"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.exteriorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorStorageError
    target = ExteriorTarget()
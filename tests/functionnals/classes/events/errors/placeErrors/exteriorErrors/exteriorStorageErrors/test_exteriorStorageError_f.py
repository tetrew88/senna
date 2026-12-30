"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.exteriorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorStorageError
    target = ExteriorTarget()
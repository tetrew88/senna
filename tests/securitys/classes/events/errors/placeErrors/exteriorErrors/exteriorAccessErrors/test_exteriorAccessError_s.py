"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.exteriorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorAccessError
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorError
    target = ExteriorTarget()
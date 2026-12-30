"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.exteriorNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorNotFound
    target = ExteriorTarget()
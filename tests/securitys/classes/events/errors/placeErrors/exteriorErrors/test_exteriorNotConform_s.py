"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorNotConform
    target = ExteriorTarget()
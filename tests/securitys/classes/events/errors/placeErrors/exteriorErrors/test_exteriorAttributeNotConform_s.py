"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorAttributeNotConform
    target = ExteriorTarget()
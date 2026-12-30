"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorAttributeNotConform
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorNotConform
    target = ExteriorTarget()
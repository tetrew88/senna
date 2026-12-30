"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.exteriorNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorNotFound
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.exteriorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorAccessError
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorError
    target = ExteriorTarget()
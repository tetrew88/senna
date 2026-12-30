"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorInactiveError
    target = ExteriorTarget()
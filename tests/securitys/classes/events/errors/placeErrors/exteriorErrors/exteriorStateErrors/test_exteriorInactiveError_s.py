"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorInactiveError
    target = ExteriorTarget()
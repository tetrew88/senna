"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorStateError
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorActiveError
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorReadOnlyError
    target = ExteriorTarget()
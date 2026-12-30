"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.exteriorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorAccessDenied
    target = ExteriorTarget()
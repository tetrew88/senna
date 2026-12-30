"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorUnlockedError
    target = ExteriorTarget()
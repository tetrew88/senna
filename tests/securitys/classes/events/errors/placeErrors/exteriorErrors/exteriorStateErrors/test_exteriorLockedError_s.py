"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorLockedError
    target = ExteriorTarget()
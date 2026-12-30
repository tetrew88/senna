"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorUnlockedError
    target = ExteriorTarget()
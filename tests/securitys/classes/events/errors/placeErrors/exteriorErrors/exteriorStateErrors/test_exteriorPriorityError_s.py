"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorPriorityError
    target = ExteriorTarget()
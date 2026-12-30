"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorPriorityError
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorStateError
    target = ExteriorTarget()
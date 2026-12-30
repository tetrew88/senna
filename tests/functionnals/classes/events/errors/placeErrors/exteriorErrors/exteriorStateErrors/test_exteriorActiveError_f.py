"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorActiveError
    target = ExteriorTarget()
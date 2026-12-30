"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorReadOnlyError
    target = ExteriorTarget()
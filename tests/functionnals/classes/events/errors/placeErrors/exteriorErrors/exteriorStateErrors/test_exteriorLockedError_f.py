"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorLockedError
    target = ExteriorTarget()
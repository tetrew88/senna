"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.exteriorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorAccessDenied
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.failedInspectExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectExterior
    target = ExteriorTarget()
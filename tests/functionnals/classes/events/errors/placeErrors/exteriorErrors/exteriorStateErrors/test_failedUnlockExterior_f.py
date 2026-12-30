"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedUnlockExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockExterior
    target = ExteriorTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedUnlockExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockExterior
    target = ExteriorTarget()
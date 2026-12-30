"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedLockExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockExterior
    target = ExteriorTarget()
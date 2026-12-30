"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedLockExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockExterior
    target = ExteriorTarget()
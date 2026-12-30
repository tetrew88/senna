"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedUnregisterExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterExterior
    target = ExteriorTarget()
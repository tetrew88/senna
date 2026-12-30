"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedUnregisterExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterExterior
    target = ExteriorTarget()
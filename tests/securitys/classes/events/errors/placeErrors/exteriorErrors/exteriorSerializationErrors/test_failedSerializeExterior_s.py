"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.failedSerializeExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeExterior
    target = ExteriorTarget()
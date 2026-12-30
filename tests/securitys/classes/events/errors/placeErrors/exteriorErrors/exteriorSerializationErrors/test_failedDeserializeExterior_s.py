"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.failedDeserializeExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeExterior
    target = ExteriorTarget()
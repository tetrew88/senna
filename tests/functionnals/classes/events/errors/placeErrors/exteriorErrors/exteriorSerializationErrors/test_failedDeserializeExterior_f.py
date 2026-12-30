"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.failedDeserializeExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeExterior
    target = ExteriorTarget()
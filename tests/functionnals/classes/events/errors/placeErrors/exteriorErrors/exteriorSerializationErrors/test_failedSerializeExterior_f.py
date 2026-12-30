"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.failedSerializeExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeExterior
    target = ExteriorTarget()
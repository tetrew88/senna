"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.externalHostSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostSerializationError
    target = ExternalHostTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.externalHostSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostSerializationError
    target = ExternalHostTarget()

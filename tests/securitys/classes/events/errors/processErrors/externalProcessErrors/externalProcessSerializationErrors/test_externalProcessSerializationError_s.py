"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.externalProcessSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessSerializationError
    target = ExternalProcessTarget()

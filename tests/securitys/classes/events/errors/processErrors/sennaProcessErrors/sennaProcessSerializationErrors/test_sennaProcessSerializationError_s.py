"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.sennaProcessSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessSerializationError
    target = SennaProcessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.sennaProcessSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessSerializationError
    target = SennaProcessTarget()

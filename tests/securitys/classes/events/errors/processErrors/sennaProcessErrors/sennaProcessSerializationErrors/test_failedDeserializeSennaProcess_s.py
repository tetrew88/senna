"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.failedDeserializeSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeSennaProcess
    target = SennaProcessTarget()

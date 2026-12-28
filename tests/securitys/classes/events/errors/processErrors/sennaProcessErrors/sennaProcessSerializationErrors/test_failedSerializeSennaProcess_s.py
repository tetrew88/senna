"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.failedSerializeSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeSennaProcess
    target = SennaProcessTarget()

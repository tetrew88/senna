"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.failedDeserializeSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeSennaProcess
    target = SennaProcessTarget()

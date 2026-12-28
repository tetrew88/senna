"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.failedSerializeSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeSennaProcess
    target = SennaProcessTarget()

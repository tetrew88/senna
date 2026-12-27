"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.failedDeserializeProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProcess
    target = ProcessTarget()

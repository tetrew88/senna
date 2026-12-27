"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.failedSerializeProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProcess
    target = ProcessTarget()

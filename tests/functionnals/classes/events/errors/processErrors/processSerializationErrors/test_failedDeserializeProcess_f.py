"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.failedDeserializeProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProcess
    target = ProcessTarget()

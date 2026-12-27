"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.failedSerializeProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProcess
    target = ProcessTarget()

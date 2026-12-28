"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.failedSerializeExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeExternalProcess
    target = ExternalProcessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.failedDeserializeExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeExternalProcess
    target = ExternalProcessTarget()

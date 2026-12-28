"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.failedDeserializeExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeExternalProcess
    target = ExternalProcessTarget()

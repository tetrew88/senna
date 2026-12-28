"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.failedSerializeExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeExternalProcess
    target = ExternalProcessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedUpdateJsonConfigFileContent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFileContent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFileContent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFileContent
    target = JsonConfigFileTarget()

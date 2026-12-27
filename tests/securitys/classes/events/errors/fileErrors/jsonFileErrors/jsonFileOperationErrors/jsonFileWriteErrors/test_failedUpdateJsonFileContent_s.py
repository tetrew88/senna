"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.failedUpdateJsonFileContent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFileContent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFileContent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFileContent
    target = JsonFileTarget()

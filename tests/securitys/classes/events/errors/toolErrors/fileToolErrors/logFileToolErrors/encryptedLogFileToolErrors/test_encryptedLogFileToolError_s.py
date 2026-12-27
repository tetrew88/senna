"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.encryptedLogFileToolErrors.encryptedLogFileToolError import *
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileToolError
    target = ToolTarget(EncryptedLogFileTool)

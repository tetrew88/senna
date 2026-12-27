"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.encryptedLogFileToolErrors.encryptedLogFileToolError import *
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileToolError
    target = ToolTarget(EncryptedLogFileTool)

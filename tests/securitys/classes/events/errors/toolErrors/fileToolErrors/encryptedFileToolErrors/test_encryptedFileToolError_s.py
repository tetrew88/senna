"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.encryptedFileToolErrors.encryptedFileToolError import *
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileToolError
    target = ToolTarget(EncryptedFileTool)

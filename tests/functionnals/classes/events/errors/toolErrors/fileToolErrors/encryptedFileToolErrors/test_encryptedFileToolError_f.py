"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.encryptedFileToolErrors.encryptedFileToolError import *
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileToolError
    target = ToolTarget(EncryptedFileTool)

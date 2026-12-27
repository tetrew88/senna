"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.encryptionToolErrors.encryptionToolError import *
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptionToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptionToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptionToolError
    target = ToolTarget(EncryptionTool)

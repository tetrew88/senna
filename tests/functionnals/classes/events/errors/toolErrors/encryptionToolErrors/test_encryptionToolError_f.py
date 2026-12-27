"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.encryptionToolErrors.encryptionToolError import *
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptionToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptionToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptionToolError
    target = ToolTarget(EncryptionTool)

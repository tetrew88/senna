"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.encryptionToolErrors.encryptionToolError import *
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptionToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptionToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptionToolError
    target = ToolTarget(EncryptionTool)
    mothers = (EncryptionToolEvent, ToolError)
    defaultValues = {
        "encryptionAction": "",
        "eventType": "encryptionToolError",
        "event": "encryption tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encryption tool error",
        "classDescription": "class contained all basic information/functinality of all encryption tool error of the core"
    }

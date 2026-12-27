"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.toolStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolStorageError
    target = ToolTarget()
    mothers = (ClassStorageError, ToolError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "toolStorageError",
        "event": "tool storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of tool storage error",
        "classDescription": "class contained all basic information/functinality of all tool storage error of the core"
    }

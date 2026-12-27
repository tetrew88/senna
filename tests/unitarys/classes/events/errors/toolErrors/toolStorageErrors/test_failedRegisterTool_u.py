"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedRegisterTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterTool
    target = ToolTarget()
    mothers = (ToolStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "toolStorageError",
        "event": "failed register tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register tool error",
        "classDescription": "class contained all basic information/functinality of a failed register tool error"
    }

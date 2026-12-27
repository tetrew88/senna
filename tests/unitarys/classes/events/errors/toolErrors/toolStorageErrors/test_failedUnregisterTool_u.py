"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedUnregisterTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterTool
    target = ToolTarget()
    mothers = (ToolStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "toolStorageError",
        "event": "failed unregister tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister tool error",
        "classDescription": "class contained all basic information/functinality of a failed unregister tool error"
    }

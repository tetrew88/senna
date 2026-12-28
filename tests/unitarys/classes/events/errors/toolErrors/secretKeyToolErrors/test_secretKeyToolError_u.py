"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.secretKeyToolErrors.secretKeyToolError import *
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyToolError
    target = ToolTarget(SecretKeyTool)
    mothers = (SecretKeyToolEvent, ToolError)
    defaultValues = {
        "secretKeyAction": "",
        "eventType": "secretKeyToolError",
        "event": "secret key tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key tool error",
        "classDescription": "class contained all basic information/functinality of all secret key tool error of the core"
    }

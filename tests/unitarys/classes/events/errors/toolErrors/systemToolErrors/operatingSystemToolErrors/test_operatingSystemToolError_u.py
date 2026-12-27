"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.operatingSystemToolErrors.operatingSystemToolError import *
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemToolError
    target = ToolTarget(OperatingSystemTool)
    mothers = (OperatingSystemToolEvent, ToolError)
    defaultValues = {
        "operatingSystemValue": "",
        "operatingSystemAction": "",
        "eventType": "operatingSystemToolError",
        "event": "operating system tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system tool error",
        "classDescription": "class contained all basic information/functinality of all operating system tool error of the core"
    }

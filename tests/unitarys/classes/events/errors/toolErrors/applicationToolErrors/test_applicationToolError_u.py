"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.applicationToolErrors.applicationToolError import *
from classes.tools.applicationTools.applicationTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationToolError
    target = ToolTarget(ApplicationTool)
    mothers = (ApplicationToolEvent, ToolError)
    defaultValues = {
        "applicationName": "",
        "applicationAction": "",
        "eventType": "applicationToolError",
        "event": "application tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application tool error",
        "classDescription": "class contained all basic information/functinality of all application tool error of the core"
    }

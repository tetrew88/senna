"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.domicileToolErrors.domicileToolError import *
from classes.tools.homeAutomationTools.domicileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileToolError
    target = ToolTarget(DomicileTool)
    mothers = (DomicileToolEvent, ToolError)
    defaultValues = {
        "domicileAction": "",
        "eventType": "domicileToolError",
        "event": "domicile tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile tool error",
        "classDescription": "class contained all basic information/functinality of all domicile tool error of the core"
    }
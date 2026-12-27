"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.systemStockageToolErrors.systemStockageToolError import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageToolError
    target = ToolTarget(SystemStockageTool)
    mothers = (SystemStockageToolEvent, ToolError)
    defaultValues = {
        "stockagePath": "",
        "stockageAction": "",
        "eventType": "systemStockageToolError",
        "event": "system stockage tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage tool error",
        "classDescription": "class contained all basic information/functinality of all system stockage tool error of the core"
    }

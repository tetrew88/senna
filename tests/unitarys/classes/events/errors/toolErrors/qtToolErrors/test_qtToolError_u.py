"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.qtToolErrors.qtToolError import *
from classes.tools.qtTools.qtTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_qtToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the QtToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = QtToolError
    target = ToolTarget(QtTool)
    mothers = (QtToolEvent, ToolError)
    defaultValues = {
        "graphicElementName": "",
        "graphicAction": "",
        "eventType": "qtToolError",
        "event": "qt tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of qt tool error",
        "classDescription": "class contained all basic information/functinality of all qt tool error of the core"
    }

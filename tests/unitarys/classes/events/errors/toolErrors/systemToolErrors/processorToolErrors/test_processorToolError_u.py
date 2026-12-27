"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.processorToolErrors.processorToolError import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorToolError
    target = ToolTarget(ProcessorTool)
    mothers = (ProcessorToolEvent, ToolError)
    defaultValues = {
        "processorValue": "",
        "processorAction": "",
        "eventType": "processorToolError",
        "event": "processor tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor tool error",
        "classDescription": "class contained all basic information/functinality of all processor tool error of the core"
    }

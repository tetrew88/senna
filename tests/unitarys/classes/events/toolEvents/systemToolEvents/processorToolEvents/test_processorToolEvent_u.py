"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.processorToolEvents.processorToolEvent import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorToolEvent
    target = ToolTarget(ProcessorTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "processorValue": "",
        "processorAction": "",
        "eventType": "processorToolEvent",
        "event": "processor tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor tool event",
        "classDescription": "class contained all basic information/functinality of all processor tool event of the core"
    }

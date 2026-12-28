"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.applicationToolEvents.applicationToolEvent import *
from classes.tools.applicationTools.applicationTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationToolEvent
    target = ToolTarget(ApplicationTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "applicationName": "",
        "applicationAction": "",
        "eventType": "applicationToolEvent",
        "event": "application tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application tool event",
        "classDescription": "class contained all basic information/functinality of all application tool event of the core"
    }

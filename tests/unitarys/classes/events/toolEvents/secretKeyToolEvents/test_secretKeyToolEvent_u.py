"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.secretKeyToolEvents.secretKeyToolEvent import *
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyToolEvent
    target = ToolTarget(SecretKeyTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "secretKeyAction": "",
        "eventType": "secretKeyToolEvent",
        "event": "secret key tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key tool event",
        "classDescription": "class contained all basic information/functinality of all secret key tool event of the core"
    }

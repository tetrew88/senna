"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.encryptionToolEvents.encryptionToolEvent import *
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptionToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptionToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptionToolEvent
    target = ToolTarget(EncryptionTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "encryptionAction": "",
        "eventType": "encryptionToolEvent",
        "event": "encryption tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encryption tool event",
        "classDescription": "class contained all basic information/functinality of all encryption tool event of the core"
    }

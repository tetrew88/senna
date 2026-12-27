"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.encryptedFileToolEvents.encryptedFileToolEvent import *
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileToolEvent
    target = ToolTarget(EncryptedFileTool)
    mothers = (FileToolEvent,)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "encryptedFileToolEvent",
        "event": "encrypted file tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file tool event",
        "classDescription": "class contained all basic information/functinality of all encrypted file tool event of the core"
    }

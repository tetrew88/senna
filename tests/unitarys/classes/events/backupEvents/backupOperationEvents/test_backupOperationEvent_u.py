"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupOperationEvent
    target = BackupTarget()
    mothers = (BackupEvent,)
    defaultValues = {
        "backupAction": "",
        "eventType": "backupOperationEvent",
        "event": "backup operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup operation event",
        "classDescription": "class contained all basic information/functinality of all backup operation event of the core"
    }

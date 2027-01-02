"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupStateEvent
    target = BackupTarget()
    mothers = (ClassStateEvent, BackupEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "backupStateEvent",
        "event": "backup state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup state event",
        "classDescription": "class contained all basic information/functinality of a backup state event"
    }

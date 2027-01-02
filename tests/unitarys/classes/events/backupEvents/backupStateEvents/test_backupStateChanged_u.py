"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupStateChanged
    target = BackupTarget()
    mothers = (BackupStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "backupStateEvent",
        "event": "backup state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup state changed event",
        "classDescription": "class contained all basic information/functinality of a backup state changed event"
    }

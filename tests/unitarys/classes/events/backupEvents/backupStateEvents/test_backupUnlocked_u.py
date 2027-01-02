"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupUnlocked
    target = BackupTarget()
    mothers = (BackupStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "backupStateEvent",
        "event": "backup unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup unlocked event",
        "classDescription": "class contained all basic information/functinality of a backup unlocked event"
    }

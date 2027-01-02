"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupLocked
    target = BackupTarget()
    mothers = (BackupStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "backupStateEvent",
        "event": "backup locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup locked event",
        "classDescription": "class contained all basic information/functinality of a backup locked event"
    }

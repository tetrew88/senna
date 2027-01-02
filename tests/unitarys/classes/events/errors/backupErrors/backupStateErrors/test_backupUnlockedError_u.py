"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupUnlockedError
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "backupStateError",
        "event": "backup unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of backup unlocked error",
        "classDescription": "class contained all basic information/functinality of a backup unlocked error"
    }

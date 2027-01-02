"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedUnlockBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockBackup
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "backupStateError",
        "event": "failed unlock backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock backup error",
        "classDescription": "class contained all basic information/functinality of a failed unlock backup error"
    }

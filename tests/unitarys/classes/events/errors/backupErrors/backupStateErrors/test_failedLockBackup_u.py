"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedLockBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockBackup
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "backupStateError",
        "event": "failed lock backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock backup error",
        "classDescription": "class contained all basic information/functinality of a failed lock backup error"
    }

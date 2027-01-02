"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedDisableBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableBackup
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "backupStateError",
        "event": "failed disable backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable backup error",
        "classDescription": "class contained all basic information/functinality of a failed disable backup error"
    }

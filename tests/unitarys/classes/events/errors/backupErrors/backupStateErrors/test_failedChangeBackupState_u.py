"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedChangeBackupState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBackupState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBackupState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBackupState
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "backupStateError",
        "event": "failed change backup state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change backup state error",
        "classDescription": "class contained all basic information/functinality of a failed change backup state error"
    }

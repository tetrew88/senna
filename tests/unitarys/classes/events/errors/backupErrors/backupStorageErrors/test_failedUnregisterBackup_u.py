"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedUnregisterBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterBackup
    target = BackupTarget()
    mothers = (BackupStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "backupStorageError",
        "event": "failed unregister backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister backup error",
        "classDescription": "class contained all basic information/functinality of a failed unregister backup error"
    }

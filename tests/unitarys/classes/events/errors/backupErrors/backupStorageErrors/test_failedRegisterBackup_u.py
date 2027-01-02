"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedRegisterBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterBackup
    target = BackupTarget()
    mothers = (BackupStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "backupStorageError",
        "event": "failed register backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register backup error",
        "classDescription": "class contained all basic information/functinality of a failed register backup error"
    }

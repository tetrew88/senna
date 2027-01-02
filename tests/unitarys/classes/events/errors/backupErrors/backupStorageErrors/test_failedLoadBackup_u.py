"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedLoadBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadBackup
    target = BackupTarget()
    mothers = (BackupStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "backupStorageError",
        "event": "failed load backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load backup error",
        "classDescription": "class contained all basic information/functinality of a failed load backup error"
    }

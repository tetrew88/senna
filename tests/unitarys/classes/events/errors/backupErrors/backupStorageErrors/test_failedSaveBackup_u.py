"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedSaveBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveBackup
    target = BackupTarget()
    mothers = (BackupStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "backupStorageError",
        "event": "failed save backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save backup error",
        "classDescription": "class contained all basic information/functinality of a failed save backup error"
    }

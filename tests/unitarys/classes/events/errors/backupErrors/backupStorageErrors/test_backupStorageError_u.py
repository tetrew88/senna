"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.backupStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupStorageError
    target = BackupTarget()
    mothers = (ClassStorageError, BackupError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "backupStorageError",
        "event": "backup storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of backup storage error",
        "classDescription": "class contained all basic information/functinality of all backup storage error of the core"
    }

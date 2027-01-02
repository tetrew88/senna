"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.backupMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupMetadataError
    target = BackupTarget()
    mothers = (ClassMetadataError, BackupError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "backupMetadataError",
        "event": "backup metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of backup metadata error",
        "classDescription": "class contained all basic information/functinality of all backup metadata error of the core"
    }

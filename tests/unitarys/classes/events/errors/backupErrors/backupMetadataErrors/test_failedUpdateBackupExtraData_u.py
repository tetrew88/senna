"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBackupExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBackupExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBackupExtraData
    target = BackupTarget()
    mothers = (BackupMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "backupMetadataError",
        "event": "failed update backup extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update backup extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update backup extra data error"
    }

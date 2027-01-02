"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBackupSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBackupSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBackupSourceName
    target = BackupTarget()
    mothers = (BackupMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "backupMetadataError",
        "event": "failed update backup source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update backup source name error",
        "classDescription": "class contained all basic information/functinality of a failed update backup source name error"
    }

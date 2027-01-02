"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBackupDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBackupDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBackupDescription
    target = BackupTarget()
    mothers = (BackupMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "backupMetadataError",
        "event": "failed update backup description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update backup description error",
        "classDescription": "class contained all basic information/functinality of a failed update backup description error"
    }

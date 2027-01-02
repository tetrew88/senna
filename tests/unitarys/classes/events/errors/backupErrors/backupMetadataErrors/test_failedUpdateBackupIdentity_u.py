"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBackupIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBackupIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBackupIdentity
    target = BackupTarget()
    mothers = (BackupMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "backupMetadataError",
        "event": "failed update backup identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update backup identity error",
        "classDescription": "class contained all basic information/functinality of a failed update backup identity error"
    }

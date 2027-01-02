"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedUpdateBackupTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBackupTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBackupTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBackupTags
    target = BackupTarget()
    mothers = (BackupTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "backupTagsError",
        "event": "failed update backup tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update backup tags error",
        "classDescription": "class contained all basic information/functinality of a failed update backup tags error"
    }

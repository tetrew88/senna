"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedRemoveBackupTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveBackupTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveBackupTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveBackupTag
    target = BackupTarget()
    mothers = (BackupTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "backupTagsError",
        "event": "failed remove backup tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove backup tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove backup tag error"
    }

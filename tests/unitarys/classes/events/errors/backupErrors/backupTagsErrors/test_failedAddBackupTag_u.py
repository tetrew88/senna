"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedAddBackupTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddBackupTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddBackupTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddBackupTag
    target = BackupTarget()
    mothers = (BackupTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "backupTagsError",
        "event": "failed add backup tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add backup tag error",
        "classDescription": "class contained all basic information/functinality of a failed add backup tag error"
    }

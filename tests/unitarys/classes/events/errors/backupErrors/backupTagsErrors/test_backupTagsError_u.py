"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.backupTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupTagsError
    target = BackupTarget()
    mothers = (ClassTagsError, BackupError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "backupTagsError",
        "event": "backup tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of backup tags error",
        "classDescription": "class contained all basic information/functinality of all backup tags error of the core"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.failedSerializeBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeBackup
    target = BackupTarget()
    mothers = (BackupSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "backupSerializationError",
        "event": "failed serialize backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize backup error",
        "classDescription": "class contained all basic information/functinality of a failed serialize backup error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.failedDeserializeBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeBackup
    target = BackupTarget()
    mothers = (BackupSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "backupSerializationError",
        "event": "failed deserialize backup",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize backup error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize backup error"
    }

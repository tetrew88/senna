"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.backupSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupSerializationError
    target = BackupTarget()
    mothers = (ClassSerializationError, BackupError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "backupSerializationError",
        "event": "backup serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of backup serialization error",
        "classDescription": "class contained all basic information/functinality of all backup serialization error of the core"
    }

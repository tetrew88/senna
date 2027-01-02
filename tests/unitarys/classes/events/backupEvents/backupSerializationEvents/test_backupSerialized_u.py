"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupSerializationEvents.backupSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupSerialized
    target = BackupTarget()
    mothers = (BackupSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "backupSerializationEvent",
        "event": "backup serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup serialized event",
        "classDescription": "class contained all basic information/functinality of a backup serialized event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupSerializationEvents.backupDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupDeserialized
    target = BackupTarget()
    mothers = (BackupSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "backupSerializationEvent",
        "event": "backup deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup deserialized event",
        "classDescription": "class contained all basic information/functinality of a backup deserialized event"
    }

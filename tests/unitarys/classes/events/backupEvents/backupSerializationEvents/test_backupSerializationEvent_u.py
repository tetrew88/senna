"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupSerializationEvents.backupSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupSerializationEvent
    target = BackupTarget()
    mothers = (ClassSerializationEvent, BackupEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "backupSerializationEvent",
        "event": "backup serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup serialization event",
        "classDescription": "class contained all basic information/functinality of a backup serialization event"
    }

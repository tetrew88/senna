"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupAccessEvent
    target = BackupTarget()
    mothers = (ClassAccessEvent, BackupEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "backupAccessEvent",
        "event": "backup access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup access event",
        "classDescription": "class contained all basic information/functinality of a backup access event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupInspected
    target = BackupTarget()
    mothers = (BackupAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "backupAccessEvent",
        "event": "backup inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup inspected event",
        "classDescription": "class contained all basic information/functinality of a backup inspected event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupPriorityChanged
    target = BackupTarget()
    mothers = (BackupStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "backupStateEvent",
        "event": "backup priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup priority changed event",
        "classDescription": "class contained all basic information/functinality of a backup priority changed event"
    }

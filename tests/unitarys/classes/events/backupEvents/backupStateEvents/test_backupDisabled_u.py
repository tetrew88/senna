"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupDisabled
    target = BackupTarget()
    mothers = (BackupStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "backupStateEvent",
        "event": "backup disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup disabled event",
        "classDescription": "class contained all basic information/functinality of a backup disabled event"
    }

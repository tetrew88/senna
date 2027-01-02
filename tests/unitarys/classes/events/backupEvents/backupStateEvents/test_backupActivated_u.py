"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupActivated
    target = BackupTarget()
    mothers = (BackupStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "backupStateEvent",
        "event": "backup activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup activated event",
        "classDescription": "class contained all basic information/functinality of a backup activated event"
    }

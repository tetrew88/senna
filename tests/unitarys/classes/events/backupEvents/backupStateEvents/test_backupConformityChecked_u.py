"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupConformityChecked
    target = BackupTarget()
    mothers = (BackupStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "backupStateEvent",
        "event": "backup conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup conformity checked event",
        "classDescription": "class contained all basic information/functinality of a backup conformity checked event"
    }

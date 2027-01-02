"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupModificationDenied
    target = BackupTarget()
    mothers = (BackupStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "backupStateEvent",
        "event": "backup modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of backup modification denied event",
        "classDescription": "class contained all basic information/functinality of a backup modification denied event"
    }

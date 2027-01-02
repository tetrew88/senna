"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupCloned import *
from tests.commons.commonOperationTests_u import *

class Test_backupCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the BackupCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = BackupCloned
    target = BackupTarget()
    mothers = (BackupLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "backupLifeCycleEvent",
        "event": "backup cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup cloned event",
        "classDescription": "class contained all basic information/functinality of a backup cloned event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupTagsEvent
    target = BackupTarget()
    mothers = (ClassTagsEvent, BackupEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "backupTagsEvent",
        "event": "backup tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup tags event",
        "classDescription": "class contained all basic information/functinality of a backup tags event"
    }

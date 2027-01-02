"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupDescriptionUpdated
    target = BackupTarget()
    mothers = (BackupMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "backupMetadataEvent",
        "event": "backup description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup description updated event",
        "classDescription": "class contained all basic information/functinality of a backup description updated event"
    }

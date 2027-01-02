"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupIdentityUpdated
    target = BackupTarget()
    mothers = (BackupMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "backupMetadataEvent",
        "event": "backup identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup identity updated event",
        "classDescription": "class contained all basic information/functinality of a backup identity updated event"
    }

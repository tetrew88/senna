"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupExtraDataUpdated
    target = BackupTarget()
    mothers = (BackupMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "backupMetadataEvent",
        "event": "backup extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup extra data updated event",
        "classDescription": "class contained all basic information/functinality of a backup extra data updated event"
    }

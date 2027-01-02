"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupSourceNameUpdated
    target = BackupTarget()
    mothers = (BackupMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "backupMetadataEvent",
        "event": "backup source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup source name updated event",
        "classDescription": "class contained all basic information/functinality of a backup source name updated event"
    }

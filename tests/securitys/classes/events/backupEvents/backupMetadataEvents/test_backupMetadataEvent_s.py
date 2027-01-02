"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupMetadataEvent
    target = BackupTarget()

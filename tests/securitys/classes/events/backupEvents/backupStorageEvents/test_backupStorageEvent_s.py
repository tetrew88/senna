"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupStorageEvent
    target = BackupTarget()

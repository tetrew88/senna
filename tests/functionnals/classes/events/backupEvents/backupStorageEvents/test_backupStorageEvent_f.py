"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupStorageEvent
    target = BackupTarget()

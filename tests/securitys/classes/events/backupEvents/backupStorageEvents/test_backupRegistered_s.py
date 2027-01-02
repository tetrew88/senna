"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupRegistered
    target = BackupTarget()

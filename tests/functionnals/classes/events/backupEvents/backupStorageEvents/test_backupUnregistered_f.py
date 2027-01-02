"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupUnregistered
    target = BackupTarget()

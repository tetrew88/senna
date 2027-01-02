"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupRegistered
    target = BackupTarget()

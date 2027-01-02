"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupRestored import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupRestored_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupRestored

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupRestored
    target = BackupTarget()

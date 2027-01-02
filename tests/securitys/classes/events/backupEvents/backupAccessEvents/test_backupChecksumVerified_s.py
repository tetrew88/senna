"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupChecksumVerified
    target = BackupTarget()

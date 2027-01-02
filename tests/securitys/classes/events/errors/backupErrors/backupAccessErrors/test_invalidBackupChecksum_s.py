"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.invalidBackupChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBackupChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBackupChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBackupChecksum
    target = BackupTarget()

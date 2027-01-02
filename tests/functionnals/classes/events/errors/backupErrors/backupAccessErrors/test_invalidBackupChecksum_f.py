"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.invalidBackupChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBackupChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBackupChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidBackupChecksum
    target = BackupTarget()

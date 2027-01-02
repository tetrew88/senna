"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.backupMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupMetadataError
    target = BackupTarget()

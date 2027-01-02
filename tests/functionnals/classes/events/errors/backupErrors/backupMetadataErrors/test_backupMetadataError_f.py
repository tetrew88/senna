"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.backupMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupMetadataError
    target = BackupTarget()

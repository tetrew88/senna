"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupIdentityUpdated
    target = BackupTarget()

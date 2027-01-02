"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupExtraDataUpdated
    target = BackupTarget()

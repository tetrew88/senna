"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupDescriptionUpdated
    target = BackupTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupSourceNameUpdated
    target = BackupTarget()

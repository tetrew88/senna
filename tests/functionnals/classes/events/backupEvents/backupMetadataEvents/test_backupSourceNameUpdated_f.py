"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupSourceNameUpdated
    target = BackupTarget()

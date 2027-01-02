"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupExtraDataUpdated
    target = BackupTarget()

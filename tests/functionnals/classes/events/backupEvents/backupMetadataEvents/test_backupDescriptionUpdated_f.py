"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupDescriptionUpdated
    target = BackupTarget()

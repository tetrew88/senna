"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupExported import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupExported_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupExported

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupExported
    target = BackupTarget()

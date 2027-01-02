"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupExported import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupExported_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupExported

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupExported
    target = BackupTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.backupAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupAccessDenied
    target = BackupTarget()

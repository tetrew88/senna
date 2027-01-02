"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupNotConform
    target = BackupTarget()

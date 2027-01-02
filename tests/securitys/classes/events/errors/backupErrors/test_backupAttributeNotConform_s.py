"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupAttributeNotConform
    target = BackupTarget()

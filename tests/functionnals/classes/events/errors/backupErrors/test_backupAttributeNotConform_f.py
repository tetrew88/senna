"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupAttributeNotConform
    target = BackupTarget()

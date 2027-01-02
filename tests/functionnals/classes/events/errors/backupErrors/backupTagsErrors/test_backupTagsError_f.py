"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.backupTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupTagsError
    target = BackupTarget()

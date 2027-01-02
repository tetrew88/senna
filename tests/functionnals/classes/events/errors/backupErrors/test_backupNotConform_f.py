"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupNotConform
    target = BackupTarget()

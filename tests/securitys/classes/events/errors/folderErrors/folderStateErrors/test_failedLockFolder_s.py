"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedLockFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockFolder
    target = FolderTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedUnlockFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockFolder
    target = FolderTarget()

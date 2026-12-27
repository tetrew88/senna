"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderEmptiness import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderEmptiness_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderEmptiness

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderEmptiness
    target = FolderTarget()

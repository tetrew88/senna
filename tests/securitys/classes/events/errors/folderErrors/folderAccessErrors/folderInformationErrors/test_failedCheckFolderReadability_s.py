"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderReadability
    target = FolderTarget()

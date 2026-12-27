"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderWritability
    target = FolderTarget()

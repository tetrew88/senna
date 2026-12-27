"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderTraversability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderTraversability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderTraversability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderTraversability
    target = FolderTarget()

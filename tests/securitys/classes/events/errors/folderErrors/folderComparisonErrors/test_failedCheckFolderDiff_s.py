"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.failedCheckFolderDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderDiff
    target = FolderTarget()

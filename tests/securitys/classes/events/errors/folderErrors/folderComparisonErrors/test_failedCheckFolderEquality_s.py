"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.failedCheckFolderEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderEquality
    target = FolderTarget()

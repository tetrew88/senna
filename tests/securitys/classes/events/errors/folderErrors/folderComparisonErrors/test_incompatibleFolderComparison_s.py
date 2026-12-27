"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.incompatibleFolderComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleFolderComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleFolderComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleFolderComparison
    target = FolderTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.incompatibleFolderComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleFolderComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleFolderComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleFolderComparison
    target = FolderTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.folderComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderComparisonError
    target = FolderTarget()

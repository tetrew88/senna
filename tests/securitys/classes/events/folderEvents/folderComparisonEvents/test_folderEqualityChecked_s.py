"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderEqualityChecked
    target = FolderTarget()

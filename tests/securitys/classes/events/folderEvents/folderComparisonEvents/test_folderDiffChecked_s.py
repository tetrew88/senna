"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderDiffChecked
    target = FolderTarget()

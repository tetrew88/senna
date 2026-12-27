"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderConformityChecked
    target = FolderTarget()

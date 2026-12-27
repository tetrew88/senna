"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderLocked
    target = FolderTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderUnlocked
    target = FolderTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderStateChanged
    target = FolderTarget()

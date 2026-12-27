"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderCloned
    target = FolderTarget()

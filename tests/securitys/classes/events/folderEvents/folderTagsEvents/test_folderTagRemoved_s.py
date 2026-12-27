"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderTagRemoved
    target = FolderTarget()

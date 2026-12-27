"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderTagAdded
    target = FolderTarget()

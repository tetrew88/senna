"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderTagsUpdated
    target = FolderTarget()

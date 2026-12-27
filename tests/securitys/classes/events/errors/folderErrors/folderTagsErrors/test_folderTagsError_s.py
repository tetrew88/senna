"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.folderTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderTagsError
    target = FolderTarget()

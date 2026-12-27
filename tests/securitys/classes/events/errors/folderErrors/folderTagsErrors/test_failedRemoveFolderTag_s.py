"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.failedRemoveFolderTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveFolderTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveFolderTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveFolderTag
    target = FolderTarget()

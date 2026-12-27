"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.failedAddFolderTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddFolderTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddFolderTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddFolderTag
    target = FolderTarget()

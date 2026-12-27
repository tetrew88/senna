"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.failedRemoveFolderTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveFolderTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveFolderTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveFolderTag
    target = FolderTarget()

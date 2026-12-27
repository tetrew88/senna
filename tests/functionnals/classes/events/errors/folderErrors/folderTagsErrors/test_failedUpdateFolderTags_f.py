"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.failedUpdateFolderTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFolderTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolderTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFolderTags
    target = FolderTarget()

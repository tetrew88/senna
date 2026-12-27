"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFolderSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolderSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFolderSourceName
    target = FolderTarget()

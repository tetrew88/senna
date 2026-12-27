"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFolderDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolderDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFolderDescription
    target = FolderTarget()

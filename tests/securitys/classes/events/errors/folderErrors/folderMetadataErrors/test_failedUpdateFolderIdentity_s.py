"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFolderIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFolderIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFolderIdentity
    target = FolderTarget()

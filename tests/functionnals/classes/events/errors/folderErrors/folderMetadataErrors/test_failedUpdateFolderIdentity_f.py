"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFolderIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolderIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFolderIdentity
    target = FolderTarget()

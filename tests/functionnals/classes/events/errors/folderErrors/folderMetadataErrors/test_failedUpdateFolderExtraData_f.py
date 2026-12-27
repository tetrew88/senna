"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFolderExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolderExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFolderExtraData
    target = FolderTarget()

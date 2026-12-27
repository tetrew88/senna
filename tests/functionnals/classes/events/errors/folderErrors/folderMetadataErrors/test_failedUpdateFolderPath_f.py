"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderPath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFolderPath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolderPath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFolderPath
    target = FolderTarget()

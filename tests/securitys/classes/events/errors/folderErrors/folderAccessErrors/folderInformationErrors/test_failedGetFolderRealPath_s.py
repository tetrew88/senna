"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderRealPath
    target = FolderTarget()

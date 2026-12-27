"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderPath
    target = FolderTarget()

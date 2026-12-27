"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderName
    target = FolderTarget()

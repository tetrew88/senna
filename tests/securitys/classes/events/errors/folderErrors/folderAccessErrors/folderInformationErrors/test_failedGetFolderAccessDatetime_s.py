"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderAccessDatetime
    target = FolderTarget()

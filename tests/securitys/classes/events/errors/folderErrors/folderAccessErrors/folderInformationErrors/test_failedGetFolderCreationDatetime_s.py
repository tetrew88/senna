"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderCreationDatetime
    target = FolderTarget()

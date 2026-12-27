"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderModificationDatetime
    target = FolderTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedUpdateFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFolder
    target = FolderTarget()

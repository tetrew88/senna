"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedCreateFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateFolder
    target = FolderTarget()

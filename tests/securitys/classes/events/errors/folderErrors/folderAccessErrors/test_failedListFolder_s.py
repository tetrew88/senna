"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedListFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedListFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedListFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedListFolder
    target = FolderTarget()

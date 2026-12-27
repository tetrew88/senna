"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedInspectFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectFolder
    target = FolderTarget()

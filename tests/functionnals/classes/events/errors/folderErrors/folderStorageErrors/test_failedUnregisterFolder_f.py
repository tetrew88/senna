"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedUnregisterFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterFolder
    target = FolderTarget()

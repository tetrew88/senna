"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedRegisterFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterFolder
    target = FolderTarget()

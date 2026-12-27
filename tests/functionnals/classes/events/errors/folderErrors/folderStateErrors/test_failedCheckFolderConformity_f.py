"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedCheckFolderConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFolderConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFolderConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckFolderConformity
    target = FolderTarget()

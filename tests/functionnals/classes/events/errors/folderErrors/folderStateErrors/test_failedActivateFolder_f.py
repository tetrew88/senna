"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedActivateFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateFolder
    target = FolderTarget()

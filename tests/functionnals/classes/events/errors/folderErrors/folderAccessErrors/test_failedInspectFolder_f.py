"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedInspectFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectFolder
    target = FolderTarget()

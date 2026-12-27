"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderPriorityError
    target = FolderTarget()

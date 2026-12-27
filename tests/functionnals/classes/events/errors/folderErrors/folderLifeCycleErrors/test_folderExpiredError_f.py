"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.folderExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderExpiredError
    target = FolderTarget()

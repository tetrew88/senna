"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.failedSerializeFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeFolder
    target = FolderTarget()

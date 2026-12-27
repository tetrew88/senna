"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.failedDeserializeFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeFolder
    target = FolderTarget()

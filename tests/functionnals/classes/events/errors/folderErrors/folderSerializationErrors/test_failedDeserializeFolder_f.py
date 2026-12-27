"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.failedDeserializeFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeFolder
    target = FolderTarget()

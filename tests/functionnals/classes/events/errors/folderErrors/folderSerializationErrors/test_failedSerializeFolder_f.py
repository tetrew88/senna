"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.failedSerializeFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeFolder
    target = FolderTarget()

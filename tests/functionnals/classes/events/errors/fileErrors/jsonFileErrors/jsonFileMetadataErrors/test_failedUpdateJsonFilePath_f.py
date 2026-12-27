"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonFilePath
    target = JsonFileTarget()

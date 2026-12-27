"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonFileSourceName
    target = JsonFileTarget()

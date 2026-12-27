"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonFileDescription
    target = JsonFileTarget()

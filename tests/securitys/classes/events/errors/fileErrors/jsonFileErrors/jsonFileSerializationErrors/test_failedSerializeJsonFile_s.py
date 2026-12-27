"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.failedSerializeJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeJsonFile
    target = JsonFileTarget()

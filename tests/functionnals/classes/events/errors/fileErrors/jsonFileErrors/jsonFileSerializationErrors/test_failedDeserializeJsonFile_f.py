"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.failedDeserializeJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeJsonFile
    target = JsonFileTarget()

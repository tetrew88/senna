"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.failedSerializeJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeJsonFile
    target = JsonFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.failedDeserializeFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeFile
    target = FileTarget()

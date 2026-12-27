"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.failedSerializeFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeFile
    target = FileTarget()

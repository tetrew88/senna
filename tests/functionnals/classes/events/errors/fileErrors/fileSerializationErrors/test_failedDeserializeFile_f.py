"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.failedDeserializeFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeFile
    target = FileTarget()

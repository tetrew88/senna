"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.failedSerializeFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeFile
    target = FileTarget()

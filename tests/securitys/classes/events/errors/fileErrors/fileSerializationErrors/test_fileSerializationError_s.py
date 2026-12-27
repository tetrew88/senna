"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.fileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileSerializationError
    target = FileTarget()

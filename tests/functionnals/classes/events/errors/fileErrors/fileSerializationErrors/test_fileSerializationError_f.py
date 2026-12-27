"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.fileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileSerializationError
    target = FileTarget()

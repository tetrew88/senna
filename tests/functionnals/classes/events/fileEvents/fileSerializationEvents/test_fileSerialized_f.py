"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileSerialized
    target = FileTarget()

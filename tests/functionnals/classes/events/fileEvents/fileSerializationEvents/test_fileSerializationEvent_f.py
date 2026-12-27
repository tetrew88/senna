"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileSerializationEvent
    target = FileTarget()

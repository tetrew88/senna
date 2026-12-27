"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileStateEvent
    target = FileTarget()

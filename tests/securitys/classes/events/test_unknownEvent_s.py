"""extra import"""
import unittest

"""core imports"""
from classes.events.unknownEvent import *
from tests.commons.commonEventTests_s import *

class Test_unknownEvent_s(CommonEventTests_s, unittest.TestCase):
    """
        security testing class of the UnknownEvent

            heritage:
                CommonEventTests_s
    """

    eventClass = UnknownEvent

"""extra import"""
import unittest

"""core imports"""
from classes.events.unknownEvent import *
from tests.commons.commonEventTests_f import *

class Test_unknownEvent_f(CommonEventTests_f, unittest.TestCase):
    """
        functional testing class of the UnknownEvent

            heritage:
                CommonEventTests_f
    """

    eventClass = UnknownEvent

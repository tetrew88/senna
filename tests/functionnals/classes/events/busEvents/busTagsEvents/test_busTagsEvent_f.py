"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusTagsEvent
    target = BusTarget()

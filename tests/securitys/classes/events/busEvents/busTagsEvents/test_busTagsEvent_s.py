"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_busTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusTagsEvent
    target = BusTarget()

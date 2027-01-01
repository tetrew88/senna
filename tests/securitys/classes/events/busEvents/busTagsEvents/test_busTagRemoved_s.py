"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_busTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusTagRemoved
    target = BusTarget()

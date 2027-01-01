"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_busTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusTagAdded
    target = BusTarget()

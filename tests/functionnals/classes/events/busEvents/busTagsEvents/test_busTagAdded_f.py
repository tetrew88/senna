"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_busTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusTagAdded
    target = BusTarget()

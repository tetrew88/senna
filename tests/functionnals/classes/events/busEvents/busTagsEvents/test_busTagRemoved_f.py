"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_busTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusTagRemoved
    target = BusTarget()

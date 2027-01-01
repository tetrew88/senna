"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_busTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusTagsUpdated
    target = BusTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostTagAdded
    target = SennaHostTarget()

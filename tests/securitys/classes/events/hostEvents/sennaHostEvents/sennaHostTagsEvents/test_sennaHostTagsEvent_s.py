"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostTagsEvent
    target = SennaHostTarget()
